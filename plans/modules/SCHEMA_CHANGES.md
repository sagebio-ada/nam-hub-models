# NAMHub schema change summary

One row for each schema (class). This file is a short overview of the module
plans. The module plans are the specification. When this file disagrees with
a module plan, the module plan is correct. The attributes of each template are
in [`../manifests/`](../manifests/). The sources are in
[BACKGROUND.md](BACKGROUND.md).

- **Last update:** 23 December 2026.
- **Starting point:** `main` at `380327d` (4.2.0), plus the approved PRs
  #19, #27 and #30 (README section 5).
- **Status:** "Existing" means that the class is in the starting point.
  "New" means that a plan adds it.
- **Decisions:** D1 to D65 are in the [README](README.md), section 4.

**Changes that apply to every existing schema:**

- M0 PR 1 splits the schema into module files. M0 PR 2 adds `class_uri`,
  `slot_uri`, mappings and enum `meaning`s, and the SSSOM mapping file
  (D31, D33). These two PRs do not change the Curator JSON.
- M0 PR 3 gives the enums one shared set of missing values (D29).

## Program, dataset and NAM records

| Schema | Status | Plan | Changes | Decisions |
|---|---|---|---|---|
| Investigation | New | M1 | ID, name, description, institution (ROR), consortium role | D34 |
| Studies | Existing | M1 | Add `investigation_id` (required), `study_design`, `experimental_factor`, `metadata_license`, `deidentification_type`, `deidentification_method`, `dbgap_accession`. Make `grant_id` multivalued. `institution` uses `InstitutionEnum`. Remove `funding_agency` | D27, D28, D34, D59 |
| Grants | Existing | M1 | `funding_agency` uses `FunderEnum` | D27 |
| People | Existing | M1 | `institution` uses `InstitutionEnum` (ROR) | D6 |
| Publications | Existing | — | No change in the plans. PR #19 changes the fields | — |
| Landscape | Existing | — | No change. PR #27 generates its dictionary | — |
| Assay | New | M2 | Links a study, a NAM, a context of use, models and devices | D34 |
| NAMPortalDataset | Existing | M2, M11 | The only dataset record. Add `assay_id`, `dataset_processing_level`, `dataset_item_count`, `dataset_size_in_bytes`, `access_requirement_id`. Remove `nam_id`, `species`, `funder`, `disease_focus` | D27, D39 |
| Datasets | Existing | M2 | Retire, after a check of the portal pages that read it | D39 |
| NAMs | Existing | M3, M11 | Add `nam_kind` (required), links to models, devices, materials, protocols and other NAMs, and the FDA section B and C method fields. Make `study_id` required. Remove `namo_class`, `namo_category`, `organism`, `tissue_or_cell_type`, `related_publications` and the four access fields. Keep `namo_id` | D35, D36, D41, D43, D44, D56 |

## Models, samples, protocols and exposures

| Schema | Status | Plan | Changes | Decisions |
|---|---|---|---|---|
| Model | Existing | M4 | Add the type-level descriptors (species, tissue, cell type, modeled disease and phenotype, cell source, genotype, 3D and co-culture fields, vendor, catalog number), and links to protocols, materials and devices. Add `study_id` and make `individual_id` optional. Make `parent_model_id` multivalued. Replace `protocol_reference` with `protocol_id`. Remove `culture_condition`. Each cell line is one row | D30, D43, D45, D49, D58 |
| Device | New | M4 | Device type, vendor, catalog number, model, material, membrane, and the device-effect assessments (FDA C.9) | D46 |
| InSilicoModel | New | M4 | Model form, description, software, scope, development datasets and data-driven fields | D9 |
| Individual | Existing | M5 | Add missing values to `sex`. Bind `ethnicity` and `reported_ancestry` to enums. Add `race` and `strain_rrid` | D15, D29, D60, D62 |
| Diagnosis | Existing | M5 | `DiagnosisEnum` stays generic and grows for each dataset | D30 |
| IBDDiagnosis | Existing | M0 | Move to `ext_ibd.yaml`. Keep `aild` | D23 |
| Treatment | Existing | M5 | `therapeutic_drug_level_unit` becomes an enum (UO). `TherapeuticAgentEnum` becomes `AgentEnum`, shared with `TestArticle` | — |
| Biospecimen | Existing | M6, M4 | Add `protocol_id`, `material_id` (lots), structured timepoints, `biological_replicate_group`, `lot_number`, `passage_number`, `authentication_method`, `preservation_method`, `device_id`, `device_lot_number`. Remove `culture_condition`, `cell_line` and `cellosaurus_id`. Move `endoscopic_status` to `IBDBiospecimen`. Make `individual_id` and `tissue` optional when the row names a model | D2, D25b, D50, D53, D54, D58 |
| IBDBiospecimen | New | M6 | Biospecimen plus `endoscopic_status` | — |
| Material | New | M7 | Type, composition, scaffold and matrix characteristics (FDA C.9), vendor, catalog number, lot, RRID. Substrates are material types | D44, D56 |
| Protocol | New | M7 | Type, version, link, parameters, materials, previous version | D24 |
| CultureProtocol | New | M4 | Protocol plus the culture and device run conditions (FDA C.8, C.9) | D24 |
| ComputationalProtocol | New | M10 | Protocol plus `analysis_type` and `software` | D24 |
| TestArticle | New | M8 | Agent, chemical IDs, preparation, storage, vehicle | — |
| Exposure | Existing | M8 | Add `individual_id`, `test_article_id`, `timepoint_reference_event`, `route_of_administration`, `dosing_frequency`, `control_role`, `control_justification`, `protocol_id`. `biospecimen_id` becomes optional. The key stays composite | D10, D37, D48 |
| ReferenceCompoundSet, ReferenceCompound | New | M8 | A named set, and one row for each compound with its expected outcome (FDA C.7) | — |

## Validation, governance and provenance

| Schema | Status | Plan | Changes | Decisions |
|---|---|---|---|---|
| ContextOfUse | New | M9 | Question, statement, decision supported, model influence, decision consequence, use tags | D38 |
| AcceptanceCriterion | New | M9 | One threshold for a metric, set before the results | D17 |
| AssessmentResult | New | M9 | One result for each target, metric and data split, with its confidence interval.  | D17 |
| CredibilityAssessment | New | M9 | One row for each NAM, context of use and framework.  | D9, D16, D40 |
| CredibilityEvidence | New | M9 | One row for each evidence item, with its comparator data | D40 |
| AICredibilityAssessment | New | M9 | CredibilityAssessment plus the FDA AI draft fields.  | D9 |
| AccessRequirement | New | M11 | Synapse access requirement and its data use terms | D12, D57 |
| Assertion, CurationRun, CurationProfile | New | M12 | The evidence for each metadata value, the curation run and its rules | D32, D42 |

## Files

| Schema | Status | Plan | Changes | Decisions |
|---|---|---|---|---|
| File (abstract) | Existing | M10, M11 | Add `dataset_id`, `size_in_bytes`, `sha256`, `file_data_type`, `compression_format`. Keep the eight context columns. M11 adds `data_use_modifiers` (a copy) and `access_requirement_id` | D27, D39, D47, D55, D57 |
| SupportingFile | Existing | M7, M9 | Add `protocol_id`. Add the type `qc_report` | D21, D24 |
| Sequencing (abstract) | Existing | M10 | Replace `protocol_link` with `protocol_id`. Move `sequencing_platform` and `library_layout` to Level 1 | D24 |
| SequencingLevel1 (abstract) | Existing | M10 | Add `paired_file_id`, `read_length`, `library_name`. Remove the read indicator value `R1&R2` | D19, D52 |
| SequencingLevel2 (abstract) | Existing | M10 | Replace the workflow fields with `protocol_id` (required). Add `genome_annotation_url` | D24 |
| SequencingLevel3and4 (abstract) | Existing | M10 | Remove `workflow_parameters_description` | D24 |
| DerivedFileMixin | New | M10 | Holds `parent_file_id` for every assay family | D4 |
| SingleCellMixin | Existing | — | No change | — |
| PeakCallingMixin | Existing | M10 | Remove. The value moves to `ComputationalProtocol.software` | D24 |
| BulkPeakAssayMixin | Existing (PR #30) | M10 | Keeps the platform and the layout as required lists on the two templates that use it | — |
| Single-cell RNA and ATAC, bulk RNA and ATAC (Levels 1, 2, 3/4), multiome (Level 3/4) | Existing | M10 | Inherited changes. The single-cell Level 2 and above templates add `barcode_whitelist_link` | — |
| BulkChIPSeqLevel3and4 | Existing (PR #30) | M10 | Inherited changes. Replace `antibody` with `material_id` | D51 |
| SoftwareArtifact and the other assay families | New | Not started | One plan for each family, after M10 | — |

## Open questions

Each module plan lists its open questions. README section 8 names the ones that
affect more than one module.
