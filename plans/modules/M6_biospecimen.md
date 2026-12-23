# M6 biospecimen: Biospecimen

**Decisions (README section 4):** D2, D4, D6, D11, D24, D25b, D27, D29, D30, D33, D36, D43, D44, D45, D47, D49, D50, D53

## Scope

Fix and extend the `Biospecimen` template on `main`:

- Link each biospecimen to the protocols that made it, and to the lots of
  the materials that it used (D50).
- Add structured timepoints and biological replicate groups.
- State the role of `tissue` and `cell_type` (D30).
- Move the IBD-only field to the IBD extension.
- State what the `Model` record holds, so that Biospecimen does not repeat it
  (D43, D45).

This PR runs after M7 (Material and Protocol). The in vitro model fields are in M4,
which runs after this PR.

## Starting point

`Biospecimen` on `main` has these slots: `study_id`, `biospecimen_id`,
`individual_id` (required), `model_id` (link to `Model`),
`parent_biospecimen_id` (multivalued),
`biospecimen_type`, `tissue` (multivalued `TissueEnum`), `cell_type`,
`cell_line`, `cellosaurus_id`, `culture_condition`, `culture_duration` and
its unit, `timepoint` (free text), `age_at_collection`, `age_unit`,
`endoscopic_status`, `sample_title`, `sample_accession` (CURIEs, for example
`geo:GSM5848444`).

`cell_line` applies only when the biospecimen has no `Model` (PR #23).
`TissueEnum` has 120 values and `CellTypeEnum` has 29 values (PR #26).

`culture_condition` is described as "in vitro culture, differentiation or
exposure conditions".

## Changes

One PR. The Curator output changes (major version: a column moves).

| Element | Change | Source and anchor (candidate) |
|---|---|---|
| `protocol_id` (new, multivalued) | The protocols that made the biospecimen from its parent (M7). The `protocol_type` of each protocol gives the derivation step (sectioning, dissociation, nuclei isolation, differentiation, extraction, culture, and others). Do not add a separate `derivation_method` column: it would repeat `protocol_type` (D27). | C2M2 `biosample.sample_prep_method` (through `protocol_type`); MC2 Part E |
| `individual_id` | Make optional (D53). Leave it blank only when the row names a `model_id` and the model has no single known donor. Each row has an `individual_id`, a `model_id` or both. Fill it for tissue and for primary cells taken from an individual. | C2M2 `biosample_from_subject` |
| `material_id` (new, multivalued) | The lot-specific `Material` rows that the biospecimen used, for example the lot of the matrix or the serum (M7, D50). Fill it only when the study reports lots. The model and its protocols name the products. | FUSION Process `reagents` (close); FDA NAM guidance C.8 |
| `timepoint` | Keep as the label (for example "baseline", "week 8"). | ISA factor value; HTAN timepoint label |
| `timepoint_offset` (new) | Numeric time from the reference event. | HTAN "days from index"; ISA factor value with unit |
| `timepoint_offset_unit` (new) | `TimeUnitEnum`. | UO |
| `timepoint_reference_event` (new) | New `TimepointReferenceEventEnum`: enrollment, diagnosis, birth, treatment or exposure start, culture start, other. | MC2 `studyIndexDate` values, extended for in vitro |
| `endoscopic_status` | Move to a new `IBDBiospecimen` template (is_a `Biospecimen`) in `ext_ibd.yaml`. Reason: an IBD-only field must not stay on the generic template. | MC2 and HTAN extension pattern |
| `culture_condition` | Change the description to culture and differentiation conditions. Test-article exposures go to M8 `Exposure`. | — |
| `tissue` | Change the description (D30). On a source row (tissue, primary cells, cell line), it is the anatomical origin. On a model row (organoid, engineered tissue, in vitro differentiated cells), it is the modeled tissue, as CELLxGENE does. A model row reaches its modeled descriptors (`species`, `tissue`, `cell_type`, `modeled_disease`, `modeled_phenotype`) through `model_id`. The parent rows give the origin. | CELLxGENE `tissue`; UBERON |
| `cell_type` | Change the description (D30): the cell types in the biospecimen (input role). The cell types that an assay observes belong to the assay file templates. | CL |
| `model_id` | No change to the slot. A biospecimen of a cell line names the `Model` row of that line (D45). Blank for tissue and for primary cells taken from an individual. | FUSION Sample `derives_from` (close) |
| `cell_source_type`, `three_d_architecture`, `coculture_configuration`, `vendor`, `catalog_number` | Do not put these on Biospecimen or `IBDBiospecimen`. They are on `Model` (M4). | — |
| `biological_replicate_group` (new) | A label shared by biospecimens that are biological replicates of one condition. The existing `technical_replicate_group` on files groups technical replicates. | EFO biological replicate (candidate); FDA NAM guidance (reproducibility) |

M8 `Exposure` reuses `timepoint_reference_event`. Put it in `core.yaml`
(M0 PR 1 rule).

Keep these unchanged:

- The keys.
- The `parent_biospecimen_id` chain (one row for each physically distinct
  stage).
- `age_at_collection` and `age_unit`.
- `sample_accession`.

The files copy `individual_id`, `model_id`, `tissue`, `cell_line` and
`biospecimen_type` from this template (D47). A PR that changes one of these
slots here changes the copy in the same way.

### FUSION mapping (D33)

Source: the FUSION (NDHCC) LinkML model, version 1.2.0-wave2r4.

- `Biospecimen` and `IBDBiospecimen` are exact mappings to `ndhcc:Sample`.
- `biological_replicate_group` maps to the FUSION `ReplicateKindEnum` value
  `biological_replicate`.
- `technical_replicate_group` (on files) maps to the FUSION
  `ReplicateKindEnum` value `technical_replicate`.

## Checks

Do the standard checks (README section 2). The Curator diff shows only these
changes:

- `Biospecimen` gains six optional columns and loses `endoscopic_status`.
  `individual_id` becomes optional. The descriptions of `culture_condition`,
  `tissue` and `cell_type` change.
- `TimepointReferenceEventEnum` has the D29 missing values that apply.
- A new `IBDBiospecimen` template has the columns of the new `Biospecimen`
  template plus `endoscopic_status`.

README section 8, question 1 adds: each row has an `individual_id` or a
`model_id` (D53).

## Assumptions

1. IBD datasets that already use `Biospecimen` can switch to
   `IBDBiospecimen`. The `endoscopic_status` values move unchanged.
2. Offsets are recorded for each biospecimen, not for each individual. Thus
   biospecimens of one study can use different reference events.

## Open questions

1. Moving `endoscopic_status` makes IBD submitters change templates. Is this
   acceptable now, or must `endoscopic_status` stay on `Biospecimen` until
   the next IBD submission?
2. GDC, HTAN and MC2 all record how a specimen was preserved (frozen, FFPE,
   fresh, and others). Preservation affects the quality of sequencing and
   imaging. Add an optional `preservation_method` (OBI or NCIT terms) in
   this PR? Recommendation: yes.
3. D45 gives each cell line a `Model` row. `cell_line` and `cellosaurus_id`
   on Biospecimen then repeat the values that `model_id` reaches (D27).
   Remove them from Biospecimen after the existing rows have a `model_id`?
   Recommendation: yes. The `cell_line` copy on files stays (D47) and is
   filled from `Model`.
4. Draft PR #28 adds `batch_id` and `biological_replicate` to Biospecimen
   and to files, and makes `individual_id` and `tissue` optional
   (D53 decides `individual_id`).
   `biological_replicate` (the number of the replicate) and
   `biological_replicate_group` (the group of the replicates) are not the
   same value. If PR #28 merges, does NAMHub need both? Recommendation: keep
   the group. It is the value that a reproducibility check needs.
