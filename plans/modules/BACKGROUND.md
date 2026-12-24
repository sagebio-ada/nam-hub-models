# Background: sources, standards and crosswalks

This file gives the background of the module plans: the sources that were
read, what each standard gives and does not give, and where each standard or
guidance item is in the NAMHub model. The [README](README.md) holds the
decisions (D1 to D66) and the rules. The module plans (M0 to M12) hold the
slots. When this file disagrees with a module plan, the module plan is
correct.

**Ontology terms in this file are candidates.** Each one gets an OLS check
before it is used (README section 2). These terms are confirmed:
`COB:0001300` (device), `OBI:0000079` (culture medium), `OBI:0001876` (cell
culture) and `IAO:0000132` (lot number).

## 1. Sources

NAMHub uses only documents that it can read in full (README section 2,
source rule). It does not use proprietary standards.

### Standards and models that give the structure

| Source | Version or part |
|---|---|
| ISA | [Abstract model](https://isa-specs.readthedocs.io/en/latest/isamodel.html) and [ISA-JSON](https://isa-specs.readthedocs.io/en/latest/isajson.html) |
| C2M2 (CFDE) | `C2M2_datapackage.json`, `stable` ([repository](https://github.com/nih-cfde/published-documentation)) |
| NAMO (Monarch Initiative) | `namo.yaml` at the pinned commit `2dba2a3` ([repository](https://github.com/monarch-initiative/namo)). It has no releases (D7) |
| FUSION (NDHCC) | LinkML model, version 1.2.0-wave2r4; v2 context-of-use and QC modules, version 1.3.0-wave3f1.1. The base model (D33) |
| Biolink Model | [Release 4.4.6](https://github.com/biolink/biolink-model/releases/tag/v4.4.6). A secondary mapping target (D42) |
| MC2 | [Data model modules](https://github.com/mc2-center/data-models) |

### Guidance that sets which fields must exist

| Source | Status |
|---|---|
| FDA CDER, [*General Considerations for the Use of New Approach Methodologies in Drug Development*](https://www.fda.gov/media/191589/download) | Draft, March 2026. Not binding. Docket FDA-2025-D-6131 |
| FDA CDRH, [*Assessing the Credibility of Computational Modeling and Simulation in Medical Device Submissions*](https://www.fda.gov/media/154985/download) | Final, November 2023. Not binding. Docket FDA-2021-D-0980 |
| FDA CDER and others, [*Considerations for the Use of Artificial Intelligence to Support Regulatory Decision-Making for Drug and Biological Products*](https://www.fda.gov/media/184830/download) | Draft, January 2025. Not binding. Docket FDA-2024-D-4689 |
| FDA and EMA, [*Guiding Principles of Good AI Practice in Drug Development*](https://www.fda.gov/media/189581/download) | January 2026. Ten principles. Not binding |
| CFDE FAIR rubric on FAIRshake | 18 metrics, from the FAIR Cookbook recipe |

OECD documents are secondary sources (D9).

### Models that give the structure of the file templates

| Area | Sources |
|---|---|
| Sequencing | [HTAN2](https://github.com/ncihtan/htan2-data-model); [HTAN1](https://github.com/ncihtan/data-models); [GDC dictionary](https://github.com/NCI-GDC/gdcdictionary); [IGVF](https://github.com/IGVF-DACC/igvfd); [HCA](https://github.com/HumanCellAtlas/metadata-schema); [CELLxGENE](https://github.com/chanzuckerberg/single-cell-curation) schema 7.1.0; INSDC SRA schemas; [HuBMAP](https://github.com/hubmapconsortium/ingest-validation-tools); [ENCODE `antibody_lot`](https://github.com/ENCODE-DCC/encoded/blob/dev/src/encoded/schemas/antibody_lot.json). GEO fields come from the MC2 GEO mapping |
| Imaging and physiology | HTAN2 imaging modules; MITI; OME-XML; [OME-NGFF 0.5](https://ngff.openmicroscopy.org/0.5/); REMBI 1.5; IDR study and screen metadata; [NWB](https://github.com/NeurodataWithoutBorders/nwb-schema); [DANDI](https://github.com/dandi/dandi-schema); MIFlowCyt and FCS 3.1/3.2 papers (D18) |
| Plate readouts, mass spectrometry, PK, code | PubChem BioAssay; EPA ToxCast [`tcpl`](https://github.com/USEPA/CompTox-ToxCast-tcpl); [SDRF-Proteomics](https://github.com/bigbio/proteomics-sample-metadata); HUPO-PSI mzML, [mzTab and mzTab-M](https://github.com/HUPO-PSI/mzTab); MetaboLights ISA-Tab; PK-DB; [CodeMeta 3](https://codemeta.github.io); [Workflow Run Crate](https://www.researchobject.org/workflow-run-crate/); CFF |

The NAMHub landscape review (restricted access; contents not reproduced) also
informed the design.

## 2. What each standard does not give

These gaps show where NAMHub must join several standards or add an element:

- **ISA** has no direct link from one data file to another. The derivation of
  a file is only expressible as Data → Process → Data. The specification
  requires no fields at the schema level.
- **C2M2** has no file-to-file, biosample-to-biosample or process construct.
  It has no processing levels and no record for an experimental model. A cell
  line is a `subject` with a granularity code.
- **NAMO** has no NAM-to-NAM relation, provenance, files, biospecimens or
  donors. It has no slots for regulatory or validation status. The context of
  use is one free-text slot on `Study`, and the cell source is free text.
- **The FDA NAM draft guidance** has no requirements for data standards,
  provenance or data integrity. Its technical characterization is written for
  cell-based and device-based NAMs.
- **The FDA CDRH credibility guidance** applies only to first-principles
  (mechanistic) models. It excludes standalone statistical and data-driven
  models. For a hybrid model it covers only the mechanistic part. It is
  written for medical devices, so the plans apply its terms to regulatory
  decisions in general. It says little about data provenance or versions.
- **The FDA AI draft guidance** covers data-driven models. It does not use the
  words "NAM" or "QSAR". It has no explainability requirement and no model
  version scheme. The FDA–EMA principles ask for explainability.

## 3. Concept map

The README maps each record to its FUSION class. This table gives the nearest
concept in the other standards. A dash means that the standard has no such
concept.

| NAMHub entity | ISA | C2M2 | NAMO | MC2 analogue |
|---|---|---|---|---|
| Investigation, Grants | Investigation | `dcc`, root `project` | — | Grant, Consortium |
| Studies | Study | `project` | `Study` | Study |
| Assay | Assay | — | — | — |
| NAMPortalDataset | Assay (as a grouping of data) | `collection` + `file_in_collection` | `Dataset` | DatasetView |
| **NAMs** (catalog entry for a method) | Protocol (method level) | — | `NAMModel` subclasses | Tool View |
| **Model** (one row for each model, cell lines too) | Material characteristics | — | `ModelSystem` fields | Model |
| Device | — | — | `MicrofluidicDesign` | — |
| Material | Protocol component | — | `matrix_composition` | — |
| Individual (donor, patient or animal) | Source | `subject` (single organism) | — | Individual |
| Biospecimen, with in vitro model instances | Sample / Material (Extract) | `biosample` + `biosample_from_subject` | — | Biospecimen |
| **InSilicoModel** | Protocol + Data | — | `InSilicoModel` subclasses | — |
| Protocol, CultureProtocol, ComputationalProtocol | Protocol (+ ProtocolParameter) | `sample_prep_method`, `analysis_type` (labels only) | `references` | `Image Protocol Link`, `Workflow *` |
| Exposure, TestArticle | Factor + FactorValue; Characteristic | `biosample_substance`, `subject_substance` | `DrugProperties` (PBPK only) | Treatment Type, Therapeutic Agent |
| File (by level) | Data (Raw / Derived Data File) | `file` + `file_describes_*` | — | File View + Level templates |
| Processing step (not stored; follows from the keys) | Process | — | — | MC2 Part E step nodes |
| ContextOfUse, CredibilityAssessment, AssessmentResult | — | — | `Study.context_of_use`, `StructuredConcordanceResult`, `ReproducibilityAssessment`, `ModelPerformance` | — |

The plans keep three levels apart (D36). `NAMs` is the catalog of methods.
`Model` holds what is the same for every instance of a model. A Biospecimen
row is one physical instance.

## 4. Provenance relations

Each relation is a key column on the row that was produced or that depends on
the target (D3, D4). It is stored once, with no reverse link. The predicates
are candidates until the OLS check.

| Relation | Link slot (on the produced or dependent row) | Predicate mapping | ISA equivalent |
|---|---|---|---|
| File derived from files | `parent_file_id` | `prov:wasDerivedFrom` | Data → Process → Data |
| File made by a protocol | `protocol_id` (required at Level 2 and above) | `prov:wasGeneratedBy`, through the step | Process `executesProtocol` |
| File describes a biospecimen | `File.biospecimen_id` | C2M2 `file_describes_*`; `IAO:0000136` is about | — |
| File is in a dataset | `File.dataset_id` | C2M2 `file_in_collection` | — |
| Output file of an in silico model | `in_silico_model_id` (in silico outputs family) | `IAO:0000136` | — |
| Protocol document describes a protocol | `SupportingFile.protocol_id` | `IAO:0000136` | — |
| Biospecimen from biospecimen | `parent_biospecimen_id` + `protocol_id` | `RO:0001000` derives from | Material `derivesFrom` + Process |
| Biospecimen from donor | `Biospecimen.individual_id` | `RO:0001000`; C2M2 `biosample_from_subject` | Sample `derivesFrom` Source |
| Biospecimen is an instance of a model | `Biospecimen.model_id` | No "is about" | — |
| Biospecimen used a lot of a material | `Biospecimen.material_id` (D50) | `RO:0002233` has input | Process input |
| Biospecimen grew in a device | `Biospecimen.device_id`, `device_lot_number` | `RO:0002233` | Process parameter |
| Model from model (organoid from a cell line, co-culture from its models) | `parent_model_id` | `prov:wasDerivedFrom` | — |
| Model from donor | `Model.study_id` + `Model.individual_id` (D49) | `RO:0001000` | — |
| Model made by a protocol | `Model.protocol_id` | FUSION `executes_protocol` (close) | Protocol |
| Model contains a material | `Model.material_id` | FUSION `matrix_or_scaffold` (close) | — |
| Protocol uses a material | `Protocol.material_id` | FUSION `reagents` (close) | Protocol component |
| NAM uses a model or a device | `NAMs.model_id`, `NAMs.device_id` | FUSION `uses_system` | — |
| Assay realizes a NAM | `Assay.nam_id` | BFO realizes | Assay |
| In silico model is an instance of a NAM | `InSilicoModel.nam_id` | FUSION `uses_software` (close) | Protocol |
| NAM derived from NAM | `parent_nam_id` | `prov:wasDerivedFrom` | — |
| NAM revises NAM | `previous_version_nam_id` | `prov:wasRevisionOf` | — |
| NAM composed of NAMs | `component_nam_id` | `BFO:0000051` has part | — |
| In silico model developed on data | `training_dataset_id`, `calibration_dataset_id`, `tuning_dataset_id`, `pretraining_dataset_id` | `prov:used` | Process inputs |
| Result computed from data | `AssessmentResult.evidence_dataset_id` | `prov:wasDerivedFrom` | — |
| NAM compared with reference data | `CredibilityEvidence.comparator_dataset_id` (D40) | A comparison predicate is needed (OLS check) | Study Factor |
| Exposure applied to a sample or an animal | `Exposure.biospecimen_id` or `Exposure.individual_id` | `RO:0002233`, on the exposure process | FactorValue on Sample |
| ChIP-seq file used an antibody | `material_id` (D51) | FUSION `reagents` (close) | Process input |
| Paired modality (for example multiome RNA and ATAC) | Level 1 `paired_file_id` (D19) | OLS check | One Sample → two Extracts |
| Replicates | `technical_replicate_group` (files), `biological_replicate_group` (Biospecimen) | — (labels) | One Extract, repeated Process |

The process nodes between these records are not stored. The keys hold enough
to derive them later. No such build is planned (D14, D26).

## 5. FDA crosswalks

These tables show where each item of the guidances is recorded. The guidances
are not binding, and most of the fields are optional (D8). A field in the
model does not show that a submission is complete. The numbers C.1 to C.9 are
NAMHub numbers. They follow the order of the items in section C of the guidance,
which has no numbers.

### FDA NAM draft guidance

| Section / item | Where it lands |
|---|---|
| A. Context of use, regulatory purpose, examples | M9 `ContextOfUse` |
| B. Cell types, species, architecture, physiological features, readouts, relevance | M4 `Model` (`species`, `tissue`, `cell_type`, `three_d_architecture`, `coculture_configuration`; M4 PR 2 translates the FDA architecture terms); M3 `physiological_features_assessed`, `endpoints_measured`, `human_relevance_rationale` |
| C.1 Dose, frequency, test substance, detection, variability | M8 `TestArticle`, `Exposure`; M7 `Protocol`; M3 `detection_method`, `instrumentation`, `material_compatibility`, `variability_sources` |
| C.2 Statistical methods, classification criteria | M3 `statistical_method`, `result_classification_criteria`; M9 `AcceptanceCriterion` |
| C.3 Predictive performance | M9 `AssessmentResult` |
| C.4 Working duration, lot-to-lot stability | M3 `assay_working_duration`; M9 `AssessmentResult` (lot-to-lot stability); lots in M6 and M7 |
| C.5 Cell type, source (commercial or patient-derived), catalog and batch number, isolation and differentiation methods, species | M4 `Model` (`cell_source_type`, `vendor`, `catalog_number`, `cell_line`, `cellosaurus_id`, `parent_model_id`, `protocol_id`, `species`); Biospecimen `lot_number`. `authentication_method` comes from NAMO, not from the guidance |
| C.6 Donor variability and phenotype | M5 `Individual`, `Diagnosis`, through `Biospecimen.individual_id` or the donor link of `Model` |
| C.7 Reference compounds and controls | M8 `Exposure.control_role`, `ReferenceCompoundSet`, `ReferenceCompound` |
| C.8 Medium, serum, antibiotics, passage, incubator, coatings | M4 `CultureProtocol`; M7 `Material`; Biospecimen `passage_number`, `material_id` |
| C.9 Device: flow, shear, matrix, scaffold (with mechanical properties), leaching, adsorption, biocompatibility | M4 `Device`; M4 `CultureProtocol` (flow, shear); M7 `Material` (matrix, scaffold: `fabrication_method`, `mechanical_properties`, `material_architecture`, `biochemical_properties`, `biocompatibility_assessment`, `substrate_compatibility`) |
| D. Comparator performance, benefits, limitations, risk contribution, objective | M9 `CredibilityAssessment`, `CredibilityEvidence`, `AssessmentResult`, `ContextOfUse.drug_development_objective` |

### FDA credibility guidances for in silico models

CDRH is the 2023 guidance for mechanistic models. AI is the 2025 draft
guidance for data-driven models. FDA–EMA is the 2026 principles.

| Step / item | Source | Where it lands |
|---|---|---|
| Question of interest | CDRH, AI | M9 `ContextOfUse.question_of_interest` |
| Context of use | CDRH, AI | M9 `ContextOfUse` (all NAMs) |
| Model influence, decision consequence | CDRH, AI | M9 `ContextOfUse.model_influence`, `decision_consequence` (D38) |
| Model risk | CDRH, AI | M9 `CredibilityAssessment.model_risk`, `model_risk_rationale` |
| Other evidence used | CDRH, AI | M9 `CredibilityAssessment.other_evidence_used` |
| Credibility evidence, 8 categories; goals and achieved levels | CDRH | M9 `CredibilityEvidence` |
| Comparator source, timing, blinding; calibration is not validation | CDRH | M9 `CredibilityEvidence.comparator_dataset_id`, `comparator_data_timing`, `analyst_blinded`; M4 `calibration_dataset_id` |
| Model description (equations, parameters, numerical methods) | CDRH App. 2 | M4 `InSilicoModel` description slots |
| Model description (inputs, outputs, architecture, features, loss, rationale) | AI 4.a.i | M4 `InSilicoModel` data-driven slots |
| Development data: splits, collection, annotation, relevance, reliability, bias | AI 4.a.ii | M9 `AICredibilityAssessment`; `InSilicoModel` dataset links |
| Training: methodology, hyperparameters, overfitting, pre-trained models, ensembles, software QA | AI 4.a.iii | M4 `InSilicoModel` |
| Test-data independence, reference method, uncertainty | AI 4.b | M9 `AICredibilityAssessment` |
| Performance metrics with confidence intervals | AI 4.a.iii, 4.b; FDA NAM D | M9 `AssessmentResult` |
| Plan, report, deviations, report availability | CDRH, AI 5–6 | M9 `credibility_plan_file_id`, `credibility_report_file_id`, `plan_deviations`, `report_availability` |
| Adequacy, and the options when a model is not adequate | CDRH, AI 7 | M9 `adequacy_outcome`, `adequacy_rationale`, `limitations` |
| Life cycle: monitoring, drift, change management | AI IV.B; FDA–EMA 9 | M9 `AICredibilityAssessment` life-cycle slots |
| Explainability, plain-language information | FDA–EMA 7, 10 | M9 `explainability_approach`, `explainability_summary`, `plain_language_summary` |
| GxP context, oversight and risk controls | FDA–EMA 2, 3 | M9 `gxp_context`, `risk_controls_description` |
| Data provenance and processing steps documented | FDA–EMA 6 | M9 `data_collection_processing_description`; keys (Section 3); M12 |

The FAIR field map in [M0](M0_core.md) gives the field for each FAIRshake
metric.

## 6. Anchors for the assay families

Each family follows the same level pattern. Its structure is anchored to an
existing model, and its values to ontologies. The sequencing families are in
[M10](M10_file.md). Each other family gets its own plan after M10 (README
section 6). Those rows are a starting point, not a commitment.

| Family | Levels | Structure anchored to | Vocabularies / IRIs |
|---|---|---|---|
| **Sequencing core** (abstract) | L1 reads, L2 aligned | HTAN2 `Sequencing` + GDC `read_group` / `aligned_reads` | SRA/INSDC `library_strategy`, `library_source`, `library_selection`, layout; instrument model → EFO/OBI (e.g. NovaSeq 6000 EFO:0008637); EDAM formats |
| Bulk RNA-seq (**on `main`**) | L1, L2, L3/4 | HTAN1 Bulk RNA-seq L1–3 (HTAN2 has none) | OBI:0003090 bulk RNA-seq |
| Single-cell / single-nucleus RNA-seq (**on `main`**) | L1, L2, L3/4 | HTAN2 `scRNA-seq` | EFO:0008913 / EFO:0009809; 10x chemistry EFO terms; CELLxGENE `suspension_type`; HCA `nucleic_acid_source` |
| Bulk chromatin (ATAC **on `main`**; ChIP Level 3/4 **in PR #30**) | L1, L2, L3/4 | HuBMAP `bulkatacseq` + GDC ChIP fields (HTAN2 has none) | EFO:0007045, EFO:0002692; EDAM narrowPeak format_3613 |
| Single-cell / single-nucleus ATAC (**on `main`**) | L1, L2, L3/4 | HTAN2 `scATAC-seq` | OBI:0002762 / OBI:0002764; fragments file per CELLxGENE |
| Multiome (paired RNA + ATAC) (**on `main`**) | L1/L2 per modality; joint L3/4 | No program has a multiome template. The RNA and ATAC templates are used for L1/L2; the joint matrix follows IGVF `content_type` "cell by gene and peak matrix". | EFO:0030059 (10x multiome) |
| Spatial transcriptomics | L1 bundle, L3, L4 | HTAN2 `SpatialOmics` (platform-neutral), with Visium specifics from HTAN1/MC2 Visium; L4 object per CELLxGENE spatial | EFO:0030005; Visium EFO:0022857 / EFO:0920058; Xenium, CosMx, GeoMx EFO terms |
| Variants (WGS, WES) | L1 fastq, L2 cram, L3 vcf | HTAN2 `BulkWES` + GDC | OBI:0002117 / OBI:0002118; EDAM VCF format_3016 |
| **Microscopy imaging** | L1–L4 + channel panel | MC2 Imaging L1–4 + `ImagingChannel`; HTAN2/MITI level meanings; OME-XML for dimensions and optics; REMBI for sample and acquisition context; OME-NGFF for Zarr | FBbi imaging method (e.g. confocal FBbi:00000251, bright-field FBbi:00000243, time-lapse FBbi:00000249); UO units; EDAM OME-TIFF format_3727 |
| High-content screening | L1 plate images, L2 features, L3 per-well/per-compound, L4 | IDR screen metadata + OME `Plate`/`Well`/`WellSample` (+ NGFF plate) | EFO:0007550 HCS; BAO plate formats, `BAO:0000184` image-based readout; CMPO phenotypes |
| Calcium imaging | L1 recording, L2 ROI traces | NWB ophys (`ImagingPlane`, `OpticalChannel`, `RoiResponseSeries`) + DANDI asset fields | No ontology term for "calcium imaging"; anchor via NWB/DANDI references |
| Multi-electrode array | L1 recording, L2 spikes/features | NWB ecephys (`ElectrodesTable`, `ElectricalSeries`) + DANDI asset fields | OBI:0003901 MEA assay |
| Flow cytometry | L1 fcs, L3 tables | MIFlowCyt modules + FCS keywords (D18) | NCIT:C16585; EDAM has no FCS format term (cite the spec) |
| **Plate-based readouts**: viability, reporter, immunoassays (ELISA, multiplex bead, PEA), FDA functional readouts (albumin, urea, LDH, ALT/AST, CYP) | L1 raw reader file, L2 normalized + plate QC, L3 concentration-response summary, L4 cross-assay | PubChem BioAssay result/outcome model + EPA ToxCast `tcpl` (plate, well type, normalization, hit call). There is no open immunoassay minimum-information standard, so these are composed from the same model. | BAO assay format, detection and endpoint; OBI ELISA OBI:0000661, PEA OBI:0003113, viability OBI:0003583, reporter OBI:0002082; controls BAO:0000080 / BAO:0000079; Z′ BAO:0000528; analytes PR/CHEBI; UO units |
| Mass spectrometry: proteomics | L1 raw/mzML, L2 features, L3 quantified, L4 | SDRF-Proteomics + PSI mzML/mzTab | PSI-MS terms; EDAM mzML format_3244, mzTab format_3681 |
| Mass spectrometry: metabolomics, LC-MS | same | MetaboLights ISA-Tab + mzTab-M | PSI-MS; CHMO:0000524 LC-MS; EDAM mzTab-M format_4058 |
| PK / ADME | L2 concentrations, L3 derived parameters, L4 model fits | PK-DB structure | BAO Cmax, clearance; STATO AUC; NCIT for CDISC-derived terms (CDISC guides not used: licence unverified) |
| Atomic force microscopy | L2 | No open standard. Method FBbi:00000259; other fields NAMHub-defined and logged | FBbi:00000259 |
| **In silico outputs and code** | Auxiliary (code), L4 predictions | `SoftwareArtifact` template from CodeMeta (`codeRepository`, `version`, `programmingLanguage`, `softwareRequirements`, `license`); run provenance mapped to Workflow Run Crate (`CreateAction` instrument/object/result ↔ NAMHub's model, input-file and output-file keys) | EDAM Docker image format_3973; IAO:0000010 software |

- A readout file reaches its test article, dose and control role through
  `biospecimen_id` and `Exposure` (D48). It does not repeat them. The copy in
  `exposure_agent` is only for filters (D47).
- Vendor formats (for example instrument raw files, SVS, CZI, Cell Ranger
  outputs) are allowed as `file_format` values. Prefer the open format (mzML,
  OME-TIFF, OME-Zarr, NWB) for processed files.
- Code, containers and scripts are `SoftwareArtifact` records, not
  `file_format` values and not `SupportingFile` files.
- Each template description gives the definition of its level in one line,
  from the anchoring model.
