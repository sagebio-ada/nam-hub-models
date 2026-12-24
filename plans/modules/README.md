# NAMHub model refactor: module plans

These files are the implementation specifications for the NAMHub LinkML model
refactor. Each module plan gives its scope, starting point, changes, PRs,
checks and assumptions. Section 8 holds the open question. Each plan refers to
the decisions in section 4 as D1 to D66.

Two files support the plans:

- [BACKGROUND.md](BACKGROUND.md): the sources, the gaps of each standard, the
  concept map, the provenance relations and the FDA crosswalks.
- [SCHEMA_CHANGES.md](SCHEMA_CHANGES.md): one row for each schema, with its
  changes and decisions.

## 1. Goal

Represent NAMs, experiments, protocols, results, analyses, computational
models and simulations, provenance and governance in the NAMHub model. The
model must support experimental reproducibility and the submission of NAM
data to the FDA. The model starts from the templates on `main` (section 5),
which come from datasets that NAMHub ingests now. The refactor anchors these
templates to existing standards and extends them.

The structure comes from three standards:

- **ISA:** the experimental graph (source, sample, extract, data, joined by
  processes that use protocols).
- **C2M2 (CFDE):** the catalog form (namespaced IDs, standard file fields,
  file-to-biosample and file-to-collection links).
- **NAMO (Monarch Initiative):** the NAM types and the data to record for
  each type.

These documents set which fields must exist:

- FDA, *General Considerations for the Use of New Approach Methodologies in
  Drug Development* (CDER, March 2026, draft). Sections B (human biological
  relevance), C (technical characterization) and D (fit for purpose).
  The guidance does not number the items of section C. The plans number them
  C.1 to C.9, in the order of the guidance. In a schema `source` value, name
  the item by its text and not by this number.
- FDA, *Assessing the Credibility of Computational Modeling and Simulation in
  Medical Device Submissions* (CDRH, November 2023, final).
- FDA, *Considerations for the Use of Artificial Intelligence to Support
  Regulatory Decision-Making for Drug and Biological Products* (CDER and
  others, January 2025, draft).
- FDA and EMA, *Guiding Principles of Good AI Practice in Drug Development*
  (January 2026).
- The CFDE FAIR rubric on FAIRshake (18 metrics). The plans use it as a
  checklist of fields that the Curator metadata must hold.

### Path of the metadata

Submitters and the Curie extraction tool fill the NAMHub templates in
Curator. Curie extracts values from source documents (protocols,
notebooks, publications, spreadsheets). The templates, with the evidence
for each value (M12), go to the FUSION knowledge base. The FUSION (NDHCC)
LinkML model is the base model. The NAMHub templates are its Curator
projection (D33). `docs/mappings.sssom.tsv` maps the NAMHub templates and
slots to it at a pinned version (D31). NAMHub does not write to the
knowledge base.

### Alignment with the FUSION model

The plans adopt these FUSION design principles. Each is a NAMHub decision
or a module change, so the plans stand alone:

| FUSION principle | NAMHub decision or plan |
|---|---|
| Context of use as a first-class record; model influence, decision consequence and risk | D38; M9 `ContextOfUse` (model influence, decision consequence), `CredibilityAssessment` (risk). The FDA texts are the source, not proprietary standards |
| Results are method-qualified rows, never true/false; thresholds are data | D17; M9 `AssessmentResult`, `AcceptanceCriterion` |
| Source versus modeled descriptors; input versus observed values | D30; M4 `Model` (`modeled_disease`, `modeled_phenotype`); M6 `tissue`, `cell_type` |
| A gap has a stated reason | D29 (missing values); M12 `resolution_state` |
| Per-value evidence: source, location, quoted text, original and normalized value, method, review state | D32; M12 `Assertion` |
| Curation profiles and how they combine; a run names its resolved specification | D32; M12 `CurationProfile`, `CurationRun` |
| Mappings carry relation, justification and review state; NAMO is never assumed equal by name | D7, D31 |
| Protocols are versioned records; data processing runs a protocol | D24; M7, M10 `ComputationalProtocol` |
| No physical instance is inferred from a plan or a class | M4 (Biospecimen rows only for materials that exist) |
| Controls, replicates and non-chemical interventions | M8 `control_role`, `exposure_type`; M6 `biological_replicate_group` |
| Credibility frameworks for each modality | D9 (FDA primary; OECD secondary) |
| Validation in levels: schema, references, semantics, domain | Section 2 checks; section 8, question 1 |
| The FUSION model is the base model; NAMHub templates are its Curator projection | D33; the table "NAMHub record → FUSION class" below |
| ISA backbone: Investigation → Study → Assay → Dataset → File | D34; M1 `Investigation`; M2 `Assay` |
| A NAM is a plan specification that a Study develops; other studies use it through an Assay | D35; M3 `NAMs.study_id`; M2 `Assay.nam_id` |
| The NAM, its system (model system or device) and its sample are separate records | D36, D43, D46; M4 `Model`, `Device`; M6 `Biospecimen` |
| Controlled enum values and a conflict as two assertions | D37; M12 `Assertion` |
| Reagents of a process, with catalog number and lot | D44; M7 `Material` |
| Context-of-use elements: decision supported, model influence, decision consequence, biomarker category, use tags | D38; M9 `ContextOfUse` |
| One Dataset class; one modality-neutral CredibilityAssessment; NAM kind | D39, D40, D41; M2 `NAMPortalDataset`; M9 `CredibilityAssessment`; M3 `nam_kind` |

The FUSION (NDHCC) LinkML model, version 1.2.0-wave2r4, is the pinned
target. The v2 context-of-use and QC modules at version 1.3.0-wave3f1.1 are
also pinned. The `ndhcc:` namespace is `https://w3id.org/ndhcc/linkml/`. The
module plans refer to these versions as "the pinned FUSION version".

Each NAMHub record maps to one FUSION class. This table is the only list of
the class mappings. The module plans give the slot mappings.

| NAMHub record | FUSION (NDHCC) class | Relation |
|---|---|---|
| Investigation | `ndhcc:Investigation` (with `ndhcc:TechnologyDevelopmentCenter` for the organization slots) | exact |
| Studies | `ndhcc:Study` | exact |
| Grants | `ndhcc:Grant` | exact |
| People | `ndhcc:Person` | exact |
| Publications | `ndhcc:Publication` | exact |
| Landscape | `ndhcc:LandscapeSurveyRecord` | exact |
| Assay | `ndhcc:Assay` | exact |
| NAMPortalDataset | `ndhcc:Dataset` | exact |
| NAMs | `ndhcc:NAM` | exact |
| Model | `ndhcc:ModelSystem` | exact |
| Device | `ndhcc:Device` | exact |
| Material | `ndhcc:ReagentFacts` | close |
| InSilicoModel | `ndhcc:Software` | close |
| Protocol, CultureProtocol, ComputationalProtocol | `ndhcc:ProtocolVersion` (one row is one version) | exact |
| Individual | `ndhcc:Source` | exact |
| Diagnosis, IBDDiagnosis, Treatment | `ndhcc:ClinicalObservation` (`observation_kind` diagnosis or therapy) | close |
| Biospecimen, IBDBiospecimen | `ndhcc:Sample` | exact |
| TestArticle | the `agent` of `ndhcc:Exposure` (a `ControlledValue` bound to CHEBI, with `dsstox_id`) | close |
| Exposure | `ndhcc:Exposure` when `exposure_type` is growth factor or cytokine, small molecule or biological agent; `ndhcc:Intervention` for the other types | close |
| ReferenceCompoundSet, ReferenceCompound | `ndhcc:ReferenceOrComparator` (a reference chemical set) | broad |
| ContextOfUse | `ndhcc:ContextOfUse` | exact |
| AcceptanceCriterion | `ndhcc:AcceptanceCriterion` (`ndhcc:QCThreshold` when scoped to an assay and level) | exact |
| AssessmentResult | `ndhcc:AssessmentResult` (`ndhcc:QualityAssessment` for QC rows) | exact |
| CredibilityAssessment | `ndhcc:CredibilityAssessment` | exact |
| AICredibilityAssessment | `ndhcc:InSilicoCredibility` | close |
| CredibilityEvidence | `ndhcc:CredibilityEvidence` | exact |
| SupportingFile and the sequencing file templates | `ndhcc:DataFile` | exact |
| AccessRequirement | `ndhcc:AccessCondition` | close |
| Assertion | `ndhcc:ControlledValue` with `ndhcc:SourceLocator` (and `ndhcc:EvidenceRecord`) | close |
| CurationRun | `ndhcc:AssertionActivity` | close |
| CurationProfile | none | — |

The plans differ from FUSION in these places:

- One LinkML source generates the Curator templates. No field exists in a
  template without a slot in the model.
- NAMHub keys are the submitter's IDs (D4, D11). FUSION mints its own IRIs
  and keeps the submitter's ID as `source_identifier`.
- A Curator column holds one normalized value. The original value, the
  resolution state and the review state of that value are `Assertion` rows
  (M12), not an inlined FUSION `ControlledValue`.
- The plans do not use the ASME V&V 40 framing (source rule). The FDA
  CDRH 2023 guidance gives the same concepts.

### What NAMs and models reference

A NAM and a model must name the protocols, cell lines, devices and materials
that define them, with their derivation and context of use. Each is a
record, and each link is stored once (D27):

| Metadata | Record | Link on `Model` | Link on `NAMs` |
|---|---|---|---|
| Protocols | `Protocol`, `CultureProtocol`, `ComputationalProtocol` (M7, M4, M10) | `protocol_id` | `protocol_id` |
| Cell line | A `Model` row with `model_type` cell line (M4, D45) | `parent_model_id` | Through `model_id` |
| Devices | `Device` (M4, D46) | `device_id` | `device_id` |
| Materials | `Material` (M7, D44) | `material_id`; the materials that a protocol uses are on the protocol | `material_id` |
| Substrates | No separate record. A matrix, hydrogel, scaffold or coating is a `Material`. A membrane or a surface of a device is on `Device` (D44) | As above | As above |
| Derivation | — | `parent_model_id`; `study_id` and `individual_id` (donor, D49); `protocol_id` (method) | `parent_nam_id`, `component_nam_id`, `previous_version_nam_id` |
| Context of use | `ContextOfUse` (M9) | Through the NAM. `Assay` names the model and the context of use together (M2) | `ContextOfUse.nam_id` (stored on the context of use) |
| Software | `InSilicoModel` (M4) | — | `InSilicoModel.nam_id` |

Section 2 (placement of materials and devices) says which of these records
names a material or a device.

## 2. Rules for every plan

- **Sourcing principle.** NAMHub does not define new concepts. Each class,
  slot and enum value gets one of these anchors, in this order of
  preference:
  1. An existing IRI: `class_uri`, `slot_uri` or `meaning`.
  2. A mapping (`exact_mappings`, `close_mappings`, `broad_mappings`,
     `narrow_mappings`). NAMO (at the pinned commit, D7), C2M2 fields and
     MC2 attributes are referenced this way.
  3. A document reference: `see_also` (a stable URL) and `source` (the
     document and section).
  4. NAMHub-minted, only when nothing above applies. The decision log
     records the reason.

  Examine each ontology ID in OLS before use. Search without an ontology
  filter first. IDs in these plans are candidates until this check.
- **Enum terms.** Put an exact term in `meaning`. Put a wider term in
  `broad_mappings` and a narrower term in `narrow_mappings`.
- **Source rule.** Use only documents that NAMHub can read in full. Do not
  use proprietary standards (for example ASME V&V 40, ISO 10991, ISO/IEC
  22989) or public copies of them. Where an FDA guidance adapts such a
  definition, use the FDA text.
- **Schema style.** Each `description` is one definitional line. Schema
  files contain no rationale, history or TODOs. Rationale goes in
  `docs/model_decisions.md`.
- **Documentation style.** Plans, the decision log and schema descriptions
  follow ASD-STE100 Simplified Technical English.
- **Existing templates.** Keep an element on `main` when it agrees with an
  established standard. Use the standard when it is better.
- **Restricted content.** The NAMHub landscape review has restricted access.
  Do not copy its content into the repository. Cite it only as "NAMHub
  landscape review (restricted access; contents not reproduced)".
- **Curator metadata only (D26).** No plan depends on a pipeline or a
  build that derives values. A value that an FDA or FAIR check needs must
  be in the Curator metadata. A value that a record reaches through a key
  column counts as present.
- **Normalization (D27).** Store each value once, on the record that owns
  it. Other records reach it through key columns. Do not add a column that
  repeats a value that a key already reaches. Store a property of an enum
  value (for example the platform of an instrument model) once, on the enum
  value. The only exceptions are the copies on files (D47) and the data use
  terms (D57). These two decisions hold the rules for the copies.
- **Keys and links.** M0 PR 2 gives the key conventions. In summary:
  - Store each relation once, on the dependent row. Do not add the reverse
    link. Example: `Assay.nam_id` links an assay to a NAM. NAMs has no
    `assay_id`.
  - A link that can point outside Synapse accepts a Synapse ID, a CURIE or
    a URL. These links are `parent_file_id`, `comparator_dataset_id`,
    `training_dataset_id`, `calibration_dataset_id`, `tuning_dataset_id`,
    `pretraining_dataset_id`, `test_dataset_id` and `evidence_dataset_id`.
- **Placement of materials, devices and protocols (D44, D46, D66).** Name each
  one on the most general record for which it is true:
  - A material that a protocol uses is on the protocol. A material that is
    part of the model (matrix, hydrogel, scaffold, coating) is on `Model`.
  - A device in which the model is grown is on `Model`. A membrane or a
    surface that is part of a device is on `Device`.
  - `NAMs` names a material only when none of its models or protocols names
    it, and a device only when none of its models names it. For example, an in
    chemico NAM has no model, so it names its substrate and plate itself.
  - `Assay` and Biospecimen name a device only when their `Model` rows name no
    device or more than one.
  - A protocol that derives or grows the model is on `Model`. Biospecimen and
    `NAMs` name only the protocols that their `Model` rows do not name, for
    example a sectioning or an extraction protocol.
  - A record of what was used names the lot: `Biospecimen.material_id` (D50),
    `Biospecimen.device_lot_number`, and `material_id` on the ChIP-seq files
    (the antibodies, D51).
- **Record types.** M12 adds an enum of template names (`target_template`). It
  lists every template in `../manifests/`, also the templates that a later PR
  adds. Only a template that is not in these plans needs a new value.
- **Live data.** A PR that adds, removes or constrains a column lists its
  migration. Do each migration in this sequence. Each change to live data is a
  separate, approved step:
  1. Before the PR merges, make a reviewed table that maps each old value to
     its new row and column. The table also keeps the old values.
  2. Merge the PR and register the new schemas in Synapse.
  3. Load the new rows and values from the table.
  4. Check the new values. Then clear the old columns.
- **Checks for every PR:**
  - `uv run linkml-lint src/namhub/schema`
  - `uv run curator-lint src/namhub/schema/namhub.yaml`
  - `uv run gen-curator -d <dir> src/namhub/schema/namhub.yaml`, then a
    diff of the generated Curator JSON against the build from `main`.
  - A PR that changes the Curator output increases `version:`. Removing or
    changing a column, a value or a key increases the major version. Adding
    optional columns or values increases the minor version. Synapse
    registration does not accept a version that is already registered. PRs that
    are released together (M10 PR 2 to PR 4 and M11) share one version.
  - Example records for each template that the PR changes, validated
    against the generated Curator JSON. Valid examples must pass. Invalid
    examples must fail: a record that has only one field, a value that is
    not in the enum, an assay value that belongs to a
    different template, a blank required value, and an empty list in a
    required multivalued field. Record what an unknown column does, because
    the generated JSON does not close `additionalProperties` (section 3).
- **Implementation.** One PR at a time, each with an independent review
  before it is opened.

## 3. Tool behavior that the plans depend on

These facts were tested on copies of the schema (linkml-curator v0.4.0):

- `class_uri`, `slot_uri`, mappings, `see_also` and enum `meaning` do not
  change the generated Curator JSON. They appear in the JSON-LD.
- A schema split into several files with relative imports gives the same
  Curator JSON, and `linkml-lint` passes on the directory.
- `gen-curator` drops LinkML `rules` without a warning. Curator cannot
  enforce a conditional requirement (for example "required when
  `biospecimen_type` is cell line"). Section 8, question 1 covers these
  checks.
- `gen-curator` ignores enum `inherits` and `include`. The inherited or
  included values do not appear in the Curator JSON, and there is no
  warning. An enum must list all its values itself.
- The generated Curator JSON does not set `additionalProperties: false`,
  and every key link is a plain string. Curator does not check that a
  linked row exists (section 8, question 1).
- `linkml-validate` (linkml 1.11.1, JSON Schema plugin) enforces LinkML
  `rules` (preconditions and postconditions) and `exactly_one_of` on each
  record. It does not report a link to a row that does not exist, and it
  does not report a duplicate `unique_keys` value. The LinkML reference
  validator (`linkml_runtime.processing.referencevalidator`) fails on a
  schema with `rules`; without rules, it did not report either error.
- `gen-curator` cannot use dynamic enums (`reachable_from`). The enum
  becomes empty, and `curator-lint` gives an error.
- Integers become text with the pattern `^-?[0-9]+$`, and `minimum_value` is
  removed. Thus a minimum of 0 is not enforced ([linkml-curator
  #13](https://github.com/Sage-Bionetworks/linkml-curator/issues/13)).
- Property keys are PascalCase (`StudyId`). There is no option for other
  forms.
- `linkml-lint` (`canonical_prefixes`) expects EFO and EDAM on their
  identifiers.org namespaces.

## 4. Decisions

| ID | Decision | Reason |
|---|---|---|
| D1 | **Done.** PR #18 and PR #22 merged with the review fixes, as version 4.0.0 (17 November 2026). | Datasets in ingestion use these templates now. The fixes removed and changed columns, so the version is a major version. |
| D2 | In vitro model instances are Biospecimen rows. Device types are a separate record (D46). `Model` holds what is the same for every instance of a model (D43). The FDA C.5 fields that describe the type are on `Model`. The instance fields stay on Biospecimen as optional columns. | `main` and CELLxGENE (`tissue_type`) record models as samples. One device type serves many biospecimens. |
| D3 | File-to-file and NAM-to-NAM links are key columns. Submitters do not enter process nodes. | Flat Curator templates cannot hold a process graph. Keys agree with C2M2 and HTAN2. |
| D4 | Keep the key names on `main` (`<entity>_id`), and use the same form for new templates. One generic `parent_file_id`, not one key for each level. | The names work as primary and foreign keys. They agree with C2M2 and HTAN2 (`HTAN_PARENT_ID`). Submitters use them now. |
| D5 | Assays: OBI term as `meaning`, with BAO terms as `exact_mappings`. | C2M2 uses OBI. FAIRshake metric 10 asks for BAO. |
| D6 | Large vocabularies: (a) static enums, extended for each dataset, for fields that submitters fill; (b) CURIE text with a `pattern` for very large lists (Cellosaurus, CHEBI). | Curator needs static lists (section 3). Some ontologies are too large for a list. |
| D7 | NAMO is used through mappings at a pinned commit (`2dba2a3`, the commit that these plans were checked against). NAMO is not imported. | NAMO is not released and changes often. |
| D8 | Required FDA fields: only the minimum set in the M4, M8 and M9 plans. All other FDA fields are optional. Change this when contributors give feedback. | The FDA guidances are not binding. |
| D9 | Credibility of models: FDA guidance is the primary source (CDRH 2023 for mechanistic models, CDER 2025 AI draft for data-driven models, the FDA NAM guidance for all NAMs). OECD documents are secondary sources for points that the FDA guidance does not cover: the (Q)SAR validation principles and the (Q)SAR Assessment Framework, GIVIMP (GD 286), GD 211, the test guidelines and the GLP principles. Explainability is optional free text. | Source rule: the OECD documents are free to read in full. They give modality-specific detail (in vitro methods, (Q)SAR) that the FDA guidance does not. The FDA–EMA principles 7 and 10 ask for explainability. |
| D10 | Animal comparator data is in scope. Animals are Individuals of a non-human species with `strain` and `genotype` (D62). | The FDA NAM guidance compares NAMs with animal studies. `main` already records animals this way. |
| D11 | IDs: study-scoped (`study_id` + local ID, for example `assay_id`) for records; global for catalog entries that cross studies, as `nam_id`, `model_id` and `investigation_id` are. The device, material, test article, compound set and protocol IDs are global too. | Agrees with C2M2. No renumbering of existing records. |
| D12 | NAMHub will host controlled-access data. | Needs the access-requirement record (M11). |
| D13 | FAIRsharing registration and program name: on hold. | — |
| D14 | One implementation plan for each module. No provenance build is planned, and no module plan depends on one. | Small, reviewable PRs. |
| D15 | Keep `ethnicity` and `reported_ancestry`, and bind them to enums. | Downstream repositories (GDC, dbGaP) use these fields. |
| D16 | Model risk has three levels: low, medium, high. The pair of model influence and decision consequence is on `ContextOfUse` (D38). | The FDA AI draft guidance uses three levels. |
| D17 | Performance, QC and validation values are rows: one result for each target, metric and data split, with its method and version, value, unit or scale, confidence interval, acceptance criterion, date and status. No result is a true/false column. | Rows hold confidence intervals, which the FDA AI draft guidance asks for. Several results for one target can coexist, each with its method and date. |
| D18 | MIFlowCyt and FCS papers can be used. Cite by DOI and use field names only. | The papers are free to read in full. |
| D19 | Paired modalities (for example multiome RNA and ATAC libraries made from the same nuclei) use `paired_file_id`. | An explicit link is clearer than a shared biospecimen. |
| D20 | Replaced by D40. Earlier text: add `comparator_dataset_id` to the dataset record (M2). | NAM data is often compared with patient or reference data. |
| D21 | Clinical and sample tables are `SupportingFile` files, with Individual, Diagnosis and Treatment records for the structured fields. No new template. | `main` already gives these tables a home. |
| D22 | HTAN2 mappings use a pinned commit. | HTAN2 changes often and has no IRIs. |
| D23 | Keep the `aild` slot on `IBDDiagnosis`. | Easier for submitters than extra Diagnosis rows. The value "No" cannot be a row. |
| D24 | Protocols are `Protocol` records with a global `protocol_id` (M7). NAMs, Biospecimen, Exposure, every file level and SOP documents link to them. Each row names the protocol that made it: wet-lab protocols for Level 1 files, computational protocols (pipelines, notebooks) for Level 2 and above. `protocol_link` and the workflow fields move onto the records. | A record holds type, version and parameters once, for many files, biospecimens and exposures (D27). |
| D25a | File IDs are Synapse IDs, made automatically on upload. Submitters do not assign file IDs. | Synapse makes IDs for all entities. |
| D25b | `timepoint` becomes a label plus a numeric offset, a UO unit and a reference event. | Timepoints become comparable across studies. |
| D26 | No pipeline. Every value that an FDA or FAIR check needs is in the Curator metadata. A value reached through a key column counts as present. The FAIRshake rubric is a checklist of fields for the Curator metadata. | No pipeline for derived values is planned. Validation reads the Curator metadata. |
| D27 | Normalize. Store each value once, on the record that owns it. Other records reach it through keys. | One source for each value. Copies cannot disagree. D47 and D57 are the exceptions. |
| D28 | The metadata licence is stored on Studies, one value for each study (`metadata_license`, M1). | The metadata of a study usually has one licence. Every record reaches it through `study_id` (D27). |
| D29 | One shared set of missing values: not reported (`NCIT:C43234`), not collected (`GENEPIO:0001620`), not applicable (`NCIT:C48660`), unknown (`NCIT:C17998`). An enum that needs a missing value uses only values from this set. Each enum lists them itself (section 3). | A required field never forces an invented value. The reason for a gap stays visible. The set follows the INSDC missing-value terms. |
| D30 | Keep source and modeled descriptors apart. Individual and source Biospecimen rows give where material came from (species, tissue, donor diagnosis). `Model` gives what a model represents (`species`, `tissue`, `cell_type`, `modeled_disease`, `modeled_phenotype`). A model Biospecimen row reaches them through `model_id`. | An iPSC-derived liver organoid has skin as its origin and liver as its modeled tissue. The donor diagnosis is not the modeled disease. |
| D31 | Record every mapping to another model or ontology (NAMO, C2M2, HTAN2, CELLxGENE, the FUSION knowledge base model, enum terms) in `docs/mappings.sssom.tsv`, with its relation, justification, confidence, review state and the pinned version of the target. The schema holds the CURIE; the SSSOM row holds why. A NAMO mapping is `skos:exactMatch` only when a reviewer accepts that the definitions agree. | One machine-readable place for the reason and the review state of each mapping. SSSOM is the standard table format for mappings. |
| D32 | Record the evidence for metadata values in the model (M12): one `Assertion` row for each value (source, location, quoted text, original and normalized value, method, review state), one `CurationRun` row for each extraction or curation run, and `CurationProfile` rows for the extraction rules and how they combine. | Curator and Curie extract metadata from source documents, and the metadata goes to the FUSION knowledge base, which keeps evidence for each value. Without these records the evidence is lost before submission (D26). |
| D33 | The FUSION (NDHCC) LinkML model is the base model. The NAMHub templates are its Curator projection. Each NAMHub class and slot gets an `exact_mappings`, `close_mappings` or `broad_mappings` CURIE to the NDHCC class or slot that it projects, at the pinned version. Start from the slot mappings of the FUSION Curator projection (release 1.1.0), which maps 80 of the 85 slots that the schema had before PR #18. (`main` now has 173 slots.) The SSSOM row holds the reason (D31). Where NDHCC uses an ISA, OBI or IAO IRI for a class, the NAMHub class uses the same IRI. | NAMHub builds on FUSION and does not replace it. The knowledge base then reads the templates without a second model. |
| D34 | Use the ISA backbone of FUSION: Investigation → Study → Assay → Dataset → File. Add `Investigation` (M1, global `investigation_id`) and `Assay` (M2, study-scoped `assay_id`). | In FUSION the Assay is the hub: it realizes one NAM in one Study, runs on the NAM's systems, carries the context of use, and produces the datasets. NAMHub had these links on three records. |
| D35 | A NAM is a separate record that one Study develops (FUSION `developed_by_study`). `NAMs.study_id` is required and means "the study that develops this NAM". Other studies use a NAM through `Assay.nam_id`. `nam_id` stays global. | FUSION keeps NAM (a plan specification, IAO:0000104) apart from Study (OBI:0000066) and keys each NAM by its developing study. |
| D36 | The NAM, the system that it uses and the sample are separate records. D43 gives the record for the system: `Model` replaces the planned `ModelSystem`. It holds the type-level descriptors: species, tissue, cell type, modeled disease and phenotype, organization level, cell source, 3D architecture, co-culture configuration, vendor and catalog number. NAMs link to models with `model_id` and to device types with `device_id` (FUSION `uses_system`). A model Biospecimen row is a physical instance and links to its model with `model_id`. | FUSION separates the NAM, the NAM system (ModelSystem or Device) and the Sample. One model serves many NAMs and many specimens (D27). |
| D37 | Use the FUSION enum values verbatim for `resolution_state`, `review_state`, `planning_state`, assessment `status`, `control_role` (FUSION ControlKindEnum) and `confidence` (FUSION MappingConfidenceEnum). Model a conflict the FUSION way: two `Assertion` rows plus a check finding, not a value. FUSION missing-value tokens (`not_stated`, `not_assessed`, `not_applicable`) map to the D29 set in SSSOM; NAMHub enums keep the D29 values. | The values then need no crosswalk. D29 stays the one missing-value rule. |
| D38 | Use the FUSION context-of-use elements. `ContextOfUse` gains `decision_supported`, `model_influence` and `decision_consequence` (moved from `CredibilityAssessment`, FUSION `DecisionSupported`), `biomarker_category` (FDA-NIH BEST) and `use_tags` (FUSION UseTagEnum, the 11 values of the pinned version). `cou_category` (FDA NAM guidance A) stays. `CredibilityAssessment` keeps `model_risk` and its rationale (FUSION `ModelRisk`). | Model influence and decision consequence depend only on the context of use (FDA CDRH 2023). FUSION records them there. Both tag sets give a 1:1 map to FUSION and keep the FDA examples. |
| D39 | `NAMPortalDataset` is the only dataset record (FUSION has one Dataset class). The `Datasets` table (syn75404713) is retired, or kept only as a portal view generated from the Dataset entities, after a check of which portal pages read it. Every dataset, external datasets too, gets a Synapse Dataset entity. | The two records repeated title, description, study, format, DOI, access type, repository, external link and data type (D27). |
| D40 | One credibility record. `ValidationAssessment` folds into `CredibilityAssessment` (FUSION has one modality-neutral CredibilityAssessment with modality subtypes). Comparator data is recorded only on `CredibilityEvidence`. This replaces D20: `comparator_dataset_id` is removed from the dataset record. | One record for each NAM, context of use and framework. FUSION records the comparator with the evidence. |
| D41 | NAM classification uses the FUSION form: `nam_kind` (FUSION NAMKindEnum, required) and `namo_id` (kept from `main`; FUSION `namo_term`). `namo_class` and `namo_category` are removed, because NAMO gives them from `namo_id`. The M3 `nam_type` enum is not added. | Fewer slots, and the values map 1:1 to FUSION. |
| D42 | The Biolink Model (release 4.4.6) is a secondary mapping target. It is not imported and does not change any template structure; FUSION stays the base model (D33). (a) Map the NAMHub records and the entity enums to Biolink classes in SSSOM (D31), with the relation and the pinned release (M0). (b) M12 `Assertion.value_origin` is replaced by `knowledge_level`, and M12 `CurationRun.run_method` by `agent_type`. Both use the Biolink enum values verbatim (KnowledgeLevelEnum, AgentTypeEnum); `not_provided` maps to the D29 set in SSSOM and the enums keep the D29 values (as D37). `assertion_method` stays on ECO (FUSION). | Biolink-based knowledge graphs can read NAMHub and FUSION data with no extra crosswalk. `value_origin` and `run_method` were NAMHub-minted; the Biolink Knowledge Level and Agent Type standard is a released, external anchor for the same ideas, and it names text-mining and data-analysis agents. |
| D43 | One record for models: extend `Model` from `main` (PR #23), with its name and `model_id`. Do not add `ModelSystem`. | `Model` is already a global record for each in vitro model, and Biospecimen and every file link to it. A second record would repeat most of its slots, and submitters would fill two similar records. |
| D44 | Add one `Material` record (M7, global `material_id`) for non-cellular products and preparations: media, supplements, growth factors, matrices, hydrogels, scaffolds, coatings, antibodies, kits. It holds the type, vendor, catalog number, lot, RRID and composition. Protocols, models and NAMs link to it. Substrates are `Material` types, not a separate record. | FDA C.8 asks for these inputs, and free text does not hold the vendor, catalog number or lot. A substrate that is added is a material, and a substrate that is part of a device is on `Device`. A third record would make submitters choose between two correct places. |
| D45 | Each cell line is one `Model` row with `model_type` cell line. Models made from the line name it in `parent_model_id`. There is no `CellLine` record. | `Model` on `main` already holds the cell line name, the Cellosaurus ID and the donor. One row for each line stores them once and connects every model made from the line, across studies. |
| D46 | One `Device` record (M4, global `device_id`) for all engineered devices that host a model, with a `device_type`. It replaces the planned `MicrophysiologicalDevice`. Instruments that only measure are not devices. | Plates, inserts, electrode arrays and bioreactors also host models, and FDA C.9 concerns apply to them. FUSION has one `Device` class. |
| D47 | Exception to D27: the files hold copies of eight values of their biospecimens (`individual_id`, `model_id`, `species`, `sex`, `tissue`, `cell_line`, `biospecimen_type`, `exposure_agent`), as on `main` (PR #23). The copies are pulled automatically from the source records. Submitters do not enter them. The source record is correct when a copy differs. A check compares them. D57 adds one more copy, `data_use_modifiers`, from the dataset. No other copies are added. | Synapse Datasets filter only on the annotations of their files. MC2, AD, NF and ELITE copy such values onto files for the same reason. |
| D48 | Extend `Exposure` from `main` (PR #23), with its slot names and its composite key. Do not add an `exposure_id`. `TestArticle` is an optional link from it. | The template is in use. Its slots match FDA C.1, and its key names each row. |
| D49 | Add an optional `study_id` to `Model`. It names the study whose Individual record holds the donor. Make `individual_id` on `Model` optional. `model_id` stays global. | `individual_id` is unique only within a study, so the link was ambiguous without a study. A pooled, commercial or co-culture model can have several donors or no known donor. |
| D50 | Add an optional, multivalued `material_id` to Biospecimen. It names lot-specific `Material` rows, when a study reports lots. | Many biospecimens share a model and a protocol, so those records cannot name the lot of each biospecimen. Lots of matrices and sera differ. |
| D51 | Replace the text slot `antibody` on the ChIP-seq files (PR #30) with `material_id`. | `antibody` holds the vendor, catalog number and lot in one text value. A `Material` row holds them in separate slots, once for all files (D27, D44). |
| D52 | Remove the value `R1&R2` from `ReadIndicatorEnum` (PR #26). A file that holds both reads has the two values R1 and R2. | `read_indicator` is a list since PR #24. Two ways to record one fact make searches incomplete. |
| D53 | Make `individual_id` on Biospecimen optional when the row names a `model_id`. Leave it blank when the model has no single known donor, or when the Individual row of the donor is in a different study. Each Biospecimen row has an `individual_id`, a `model_id` or both. | A biospecimen of a pooled or commercial model can have no single known donor (D49). A model can serve several studies, but its donor is recorded in one. A required value would force an invented or a duplicate Individual row (D27). |
| D54 | Make `tissue` on Biospecimen optional when the row names a `model_id`. On a model row, leave it blank: `Model.tissue` gives the modeled tissue. Each Biospecimen row has a `tissue`, a `model_id` or both. | One model has many biospecimens. Submitters would enter the same tissue on each one, and the values could disagree (D27, D30). |
| D55 | New file columns use the existing values. `file_data_type` uses `DataCategoryEnum`. `compression_format` uses three values of `FileFormatEnum` (`gzip`, `bgzip`, `zip`), listed in a small enum, as the file templates on `main` do for `file_format`. | One set of values lets a search compare a dataset with its files. An enum must list its own values (section 3). |
| D56 | Each item that an FDA guidance asks a submitter to report has a field, even when no dataset filters on it. The field can be optional (D8). `Material` gains six fields for scaffolds and matrices (M7), and `NAMs` gains three fields for the test method (M3). | The guidance is the reason to collect a value. A use as a filter is not a condition. FDA C.9 lists the critical characteristics of scaffolds and matrices, and C.1 lists the test method details. |
| D57 | The data use terms (`data_use_modifiers`) stay on `NAMPortalDataset`, for open and controlled data, with `conditions_of_access`. Files get a copy that is pulled automatically. `AccessRequirement` holds the terms of its own AR. The terms are removed only from NAMs. A file can name its own `access_requirement_id` when it differs from its dataset. NAMHub records ARs and does not assign them from annotations. | A user must see the terms on the data. An open dataset has no AR, but it can have terms. A check compares the terms of the dataset, its ARs and its files. |
| D58 | Remove `culture_condition` from `Model` and Biospecimen, and `cell_line` and `cellosaurus_id` from Biospecimen, after their values are on `CultureProtocol` and `Model` rows (M4 PR 2). Each cell line biospecimen names a `Model`. The `cell_line` copy on files stays (D47). | The records hold the same values once (D27, D45). |
| D59 | Portal tables: `Studies.institution` stays, next to `Investigation.institution`. `People.grant_id` and `Publications.grant_id` stay. `Publications.dataset_alias` stays an accession, and `Studies.nams_tech_focus` stays free text. The People table is not public, so `email` is not shown on the portal. | A study can have a different lead institution, and People does not have a row for each lead. A person or a publication can have a grant that is not the grant of its study. |
| D60 | `ethnicity` and a new optional `race` on Individual use the OMB 1997 categories, through NCIT. | GDC and dbGaP use them. The 2024 revision combines the two fields in one question. |
| D61 | Checks: state the rules about one record as LinkML `rules`, `any_of` and `exactly_one_of` in the schema. Implement the rules across records as a `linkml-validate` plugin (section 8). Ask for conditional rules in linkml-curator as a feature request. | The model holds every rule that LinkML can state. A separate script can drift from the model. |
| D62 | Record animals only on Individual. `Model` has no animal rows, `nam_kind` has no `in_vivo_system` value, and `namo_id` does not use `AnimalModel`. Descriptions on Individual name animals explicitly. | Individual on `main` covers donors, patients and animals, and has `species`, `strain` and `genotype`. An animal is not a NAM. |
| D63 | Anchors: put an NCIT term in a mapping and not in `slot_uri`. Give fields of other models that have no IRI a NAMHub-defined prefix that points to a fixed version. Give no `slot_uri` to a slot that is a key in one template and a link in others. | An NCIT term is a class and not a property. One slot has one definition, so it cannot have a different predicate in each template. |
| D64 | An `Assertion` is required for each value that a tool extracts automatically. For manual entry, one assertion for the record is sufficient. The source location is one type and location pair. NAMHub does not store the FUSION IRI of a record. | Automatic values need evidence for each value. The pair covers all source types. FUSION keeps the NAMHub ID. |
| D65 | If draft PR #28 merges: keep `biological_replicate_group` and do not add the replicate number; keep `control_role` and do not add `exposure_role`; allow platform and layout lists on processed files only when a file can have no Level 1 file in NAMHub. | A reproducibility check needs the group. Two slots with one purpose make searches incomplete. Level 1 files hold the platform and the layout. |
| D66 | A protocol is on the most general record for which it is true. Biospecimen and `NAMs` name only the protocols that their `Model` rows do not name. | The same rule as for materials and devices (D44, D46). Each link is stored once (D27). |

## 5. Starting point

Every module plan starts from `main` at commit `380327d` (version 4.2.0),
plus three approved PRs that are not merged yet. The plans treat these three
PRs as part of `main`.

| PR | State (23 December 2026) | Content | Modules |
|---|---|---|---|
| [#18](https://github.com/sagebio-ada/nam-hub-models/pull/18), [#22](https://github.com/sagebio-ada/nam-hub-models/pull/22) | Merged (4.0.0) | Record, sequencing and dataset templates | All |
| [#23](https://github.com/sagebio-ada/nam-hub-models/pull/23) | Merged (4.1.0) | `Model`, `Exposure`, `model_id` on Biospecimen, context columns on files | M4, M6, M8, M10 |
| [#24](https://github.com/sagebio-ada/nam-hub-models/pull/24) | Merged (4.1.0) | Accessions, `sra` format, `read_indicator` as a list, `not_reported` library preparation | M6, M10 |
| [#26](https://github.com/sagebio-ada/nam-hub-models/pull/26) | Merged (4.2.0) | Tissue, cell type, platform, funder and disease focus values | M0, M1, M6 |
| [#19](https://github.com/sagebio-ada/nam-hub-models/pull/19) | Approved, open | Publications fields | M0, M1 |
| [#27](https://github.com/sagebio-ada/nam-hub-models/pull/27) | Approved, open | Generated Landscape dictionary | M0, M1 |
| [#30](https://github.com/sagebio-ada/nam-hub-models/pull/30) | Approved, open (4.3.0) | Bulk ChIP-seq Level 3/4, `file_content`, pooled platforms and layouts | M10 |

PRs #19 and #30 conflict with `main`. Resolve these points when the open PRs
merge:

- **PR #30:** `SequencingPlatformEnum` has four of its values already
  (NextSeq 550, HiSeq 2000, HiSeq 2500 and Ion Torrent Proton). Git marks
  only a part of the repeated values as a conflict. A repeated key makes the
  schema fail to load.
- **PR #19:** `TissueEnum` has 21 of its values already. Two have a
  different term: hippocampus (`UBERON:0001954` on `main`, `UBERON:0002421`
  in the PR) and skin (`UBERON:0000014` on `main`, `UBERON:0002097` in the
  PR). `UBERON:0000014` is "zone of skin" and `UBERON:0002097` is "skin of
  body", so select one term for each value. Some new values are near values
  on `main`: cardiac muscle tissue (heart muscle) and bone tissue (bone).
- **PR #27:** its generated `docs/landscape-dictionary.md` gives version 4.1.0.
  Generate it again when the PR merges, and again after PR #19, which adds a
  value to `AssayEnum`.

Draft PRs are not part of the starting point:

- **#28** changes Biospecimen, Exposure and the sequencing templates. D65 gives
  the rules for the points where it touches the plans.
- **#29** adds values to `DiagnosisEnum`. It agrees with M5.

If `main` changes before a module PR starts, the PR starts from the latest
`main`.

## 6. Status

| Module | Plan | Status |
|---|---|---|
| PRs #18, #22, #23, #24, #26 | — | Merged (section 5) |
| PRs #19, #27, #30 | — | Approved, not merged (section 5) |
| M0 core: module split, anchors, key conventions, FAIR field map | [M0_core.md](M0_core.md) | Ready |
| M1 program: Investigation, Studies, People, Grants, Publications, Landscape | [M1_program.md](M1_program.md) | Ready |
| M2 assay and dataset: Assay, NAMPortalDataset (`Datasets` retired, D39) | [M2_dataset.md](M2_dataset.md) | Ready |
| M3 NAM catalog | [M3_nam.md](M3_nam.md) | Ready |
| M4 model: Model, cell lines, culture protocols, devices, in silico models | [M4_model.md](M4_model.md) | Ready |
| M5 individual: Individual, Diagnosis, Treatment | [M5_individual.md](M5_individual.md) | Ready |
| M6 biospecimen | [M6_biospecimen.md](M6_biospecimen.md) | Ready |
| M7 protocol: Protocol, Material | [M7_protocol.md](M7_protocol.md) | Ready |
| M8 exposure: Exposure, TestArticle, ReferenceCompoundSet, ReferenceCompound | [M8_exposure.md](M8_exposure.md) | Ready |
| M9 validation: context of use, credibility, results | [M9_validation.md](M9_validation.md) | Ready |
| M10 file: shared File and sequencing templates | [M10_file.md](M10_file.md) | Ready |
| M10 further assay families: imaging, plate readouts, mass spectrometry, in silico outputs and code (`SoftwareArtifact`), and others | — | Not started. One plan for each family, after M10 |
| M11 governance | [M11_governance.md](M11_governance.md) | Ready |
| M12 provenance: Assertion, CurationRun, CurationProfile | [M12_provenance.md](M12_provenance.md) | Ready |
| Provenance build | — | Not planned (D14). No module plan depends on it |

## 7. Order

1. M0 PR 1 (module split), then M0 PR 2 (decision log and anchors), then M0
   PR 3 (missing values).
2. M7 adds the `Material` record and then the `Protocol` record. M3, M4, M6,
   M8 and M10 link to them.
3. M5, M6 and M10 change the existing record and sequencing templates. M6 and
   M10 follow M7. M11 follows M10 PR 2, because the file columns need
   `File.dataset_id`. Release M11 together with M10 PR 2 to PR 4, so that the
   file templates change once.
4. M1 is small and independent. It adds `Investigation`, which Studies links to.
5. M8 follows M5, M6 and M7, and comes before M4 PR 2. The M4 PR 2 migration
   makes `Exposure` rows, and they then have all the M8 columns.
6. M4 follows M6 and M7. M4 PR 1 adds `CultureProtocol` and `Device`. M4 PR 2
   extends `Model`, which links to both, and changes the Biospecimen columns
   that depend on `Model`. M4 PR 3 adds `InSilicoModel`.
7. M3 follows M4 PR 2, because NAMs links to `Model`, `Device` and `Material`.
   It also follows M11, which adds `NAMs.access_requirement_id`.
8. M12 follows M3, because `CurationProfile` uses the `nam_kind` enum. It
   follows M10 PR 3, because a computed `Assertion` names a
   `ComputationalProtocol`. It also needs the M0 mappings file (D31).
9. M2 adds `Assay`. M2 follows M1, M3 and M4 PR 2, because Assay links to
   Studies, NAMs, `Model` and `Device`. `Assay.context_of_use_id` is a key
   column from the start; its link check starts when M9 PR 1 adds
   `ContextOfUse`.
10. M9 follows M3, M4, M7, M8 and M12.

## 8. Record checks and open questions across modules

1. **Checks that Curator cannot enforce.** Curator drops conditional rules
   and does not check links (section 3). The checks fall in three groups.
   This is the only list of them. The module plans refer to it.

   **(i) Rules about one record.** LinkML can state them, and
   `linkml-validate` enforces them (section 3):
   - M2: a `NAMPortalDataset` row has an `assay_id` when a NAMHub study
     produced the data. A blank value is correct only for an external reference
     dataset.
   - M4: an `InSilicoModel` row has `model_inputs`, `model_outputs` and
     `model_architecture` when `model_form` is data-driven or hybrid.
   - M4: a row of `Model` with `cell_line` or `cellosaurus_id` has
     `model_type` cell line, and a row with `model_type` cell line has a
     `cell_line` (D45).
   - M4: a row of `Model` with an `individual_id` has a `study_id` (D49).
   - M4: each Biospecimen row has an `individual_id` or a `model_id` (D53), and
     a `tissue` or a `model_id` (D54). A row with `biospecimen_type` cell line
     has a `model_id` (D58). These rules start with M4 PR 2.
   - M8: each Exposure row names exactly one of `biospecimen_id` and
     `individual_id`.
   - M8: a `TestArticle` for a chemical has at least one of `agent`, `chebi_id`,
     `pubchem_cid` and `dtxsid`.
   - M9: an `AssessmentResult` has `result_value` or `value_text`, and has
     `outcome` when it names a criterion.
   - M9: an `AcceptanceCriterion` has a `threshold_upper` when
     `comparator_operator` is within range.
   - M9: a `CredibilityAssessment` has a `validation_status` when
     `credibility_framework` is the FDA NAM guidance.

   **(ii) Rules across records.** LinkML cannot state them, and the LinkML
   validators do not check them (section 3):
   - Every key link names an existing row. The links are the rows of
     `../manifests/keys_and_links.csv` that have a `Links To` value. A link
     that can point outside NAMHub is checked only when it is a Synapse ID.
     A link to a study-scoped ID is checked together with its `study_id` (for
     example the donor of a `Model`, D49). D26 counts values reached through
     keys as present, so a broken link is missing data.
   - M1: the prefix of each `landscape_id` is an `investigation_id`.
   - M2, M10: each `assay` value of a file is one of the `assay` values of the
     Assay that the file reaches through `dataset_id` and `assay_id`.
   - M4: for a Biospecimen row with `biospecimen_type` cell line or primary
     cells that names a `model_id`, the `Model` row has a `cell_source_type`.
     Also, a `Model` row with a `vendor` (a purchased item) has a
     `catalog_number`, or each Biospecimen row that is its source material has
     a `lot_number` (D8).
   - M6: each `Material` row that a Biospecimen names has a `lot_number`
     (D50).
   - M4: a Biospecimen row with no `tissue` names a `Model` that has a `tissue`
     (D54). This rule starts with M4 PR 2.
   - No identifier names two different rows in one study, and no global
     identifier names two different rows.
   - D47: each context value on a file equals a value of its source record
     (M10, M11).
   - D57: the `data_use_modifiers` of a dataset include the terms of each AR
     that it names (M11).
   - M8: `exposure_agent` equals the `test_article_name` of the row that
     `test_article_id` names.
   - M12: each `Assertion` names an existing record, and an existing field when
     `target_field` is not blank. When a field has assertions with
     `resolution_state` resolved or provisional, at least one of them that is
     not `curator_rejected` has the value of the record. The check reports the
     other values as conflicts, not as errors.
   - M12: an `Assertion` from a run with `agent_type` `data_analysis_pipeline`
     or `computational_model` has a `protocol_id`. Each other `Assertion` has
     a `source_id`.
   - M9: when `credibility_framework` is an in silico framework (FDA CDRH 2023,
     FDA AI draft or OECD (Q)SAR), `in_silico_model_id` and `model_risk` have
     values, and the linked `ContextOfUse` has `model_influence` and
     `decision_consequence`.
   - M9: a numeric result agrees with its criterion and `outcome`. A
     credibility comparator dataset is not a training,
     tuning or calibration dataset of the same model.
     `AICredibilityAssessment` is only for data-driven or hybrid models,
     and a hybrid model has one assessment under each FDA framework.

   **(iii) Rules about the schema.** They run in CI on the schema, not on
   records:
   - D29: the missing-value copies in each enum match the shared set.
   - D31: each mapping in the schema has a row in the SSSOM file.

   **Method.** D61 gives it. Run one `linkml-validate` command on records exported
   from Synapse, with the Curator keys mapped back to slot names.

   **Open:** who owns the export and the validation run. No module PR depends on
   the answer.
