# M6 biospecimen: Biospecimen

**Decisions (README section 4):** D2, D4, D6, D11, D24, D25b, D27, D29, D30,
D33, D36, D43, D44, D45, D47, D49, D50, D53, D54, D58, D65

## Scope

Fix and extend the `Biospecimen` template on `main`:

- Link each biospecimen to the protocols that made it, and to the lots of
  the materials that it used (D50).
- Add structured timepoints and biological replicate groups.
- State the role of `cell_type` (D30).
- Add the fields of a model instance: lot and passage number (FDA C.5 and C.8)
  and authentication (NAMO) (D2).
- Move the IBD-only field to the IBD extension.
- State what the `Model` record holds, so that Biospecimen does not repeat it
  (D43, D45).

This PR runs after M7 (Material and Protocol). M4 PR 2 runs after this PR. It
changes the columns that depend on `Model`.

## Starting point

`Biospecimen` on `main` has these slots: `study_id`, `biospecimen_id`,
`individual_id` (required), `model_id` (link to `Model`),
`parent_biospecimen_id` (multivalued),
`biospecimen_type`, `tissue` (required, multivalued `TissueEnum`), `cell_type`,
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
| `protocol_id` (new, multivalued) | The protocols that made the biospecimen from its parent (M7) and that its `Model` does not name (README section 2). The `protocol_type` of each protocol gives the derivation step (sectioning, dissociation, nuclei isolation, extraction, and others). Do not add a separate `derivation_method` column: it would repeat `protocol_type` (D27). | C2M2 `biosample.sample_prep_method` (through `protocol_type`); MC2 Part E |
| `material_id` (new, multivalued) | The lot-specific `Material` rows that the biospecimen used, for example the lot of the matrix or the serum (M7, D50). Fill it only when the study reports lots. The model and its protocols name the products. | FUSION Process `reagents` (close); FDA NAM guidance C.8 |
| `timepoint` | Keep as the label (for example "baseline", "week 8"). | ISA factor value; HTAN timepoint label |
| `timepoint_offset` (new) | Numeric time from the reference event. | HTAN "days from index"; ISA factor value with unit |
| `timepoint_offset_unit` (new) | `TimeUnitEnum`. | UO |
| `timepoint_reference_event` (new) | New `TimepointReferenceEventEnum`: enrollment, diagnosis, birth, treatment or exposure start, culture start, other, with the D29 missing values that apply. | MC2 `studyIndexDate` values, extended for in vitro |
| `endoscopic_status` | Move to a new `IBDBiospecimen` template (is_a `Biospecimen`) in `ext_ibd.yaml`. Reason: an IBD-only field must not stay on the generic template. | MC2 and HTAN extension pattern |
| `preservation_method` (new) | How the specimen was preserved: fresh, frozen, cryopreserved, FFPE, OCT embedded, other, with the D29 missing values. Preservation affects the quality of sequencing and imaging. | GDC, HTAN and MC2 record it. New enum: `OBI:0000971` fresh specimen, `OBI:0000922` frozen specimen, `NCIT:C16475` Cryopreservation, `NCIT:C143028` Formalin-Fixed Paraffin-Embedded; OCT embedded has no exact term |
| `cell_type` | Change the description (D30): the cell types in the biospecimen (input role). The cell types that an assay observes belong to the assay file templates. | CL |
| `model_id` | No change to the slot. A biospecimen of a cell line names the `Model` row of that line (D45). Blank for tissue and for primary cells taken from an individual. | FUSION Sample `derives_from` (close) |
| `lot_number` (new) | The lot of the source cells. | FDA C.5; `IAO:0000132` (lot number). Text |
| `passage_number` (new) | The passage number of the cells. | FDA C.8; NAMO `passage_range` (close). Integer |
| `authentication_method` (new, multivalued) | How the cells were authenticated: STR profiling, mycoplasma testing, species verification. | NAMO `authentication_method`. New enum; OBI and NCIT meanings |
| `biological_replicate_group` (new) | A label shared by biospecimens that are biological replicates of one condition. The existing `technical_replicate_group` on files groups technical replicates. Do not add the number of the replicate (D65). | EFO biological replicate (candidate); FDA NAM guidance (reproducibility) |

Rules for a model instance:

- Record `lot_number` and `authentication_method` on the row of the source
  material, for example the vial of the cell line. A derived row (for example
  an organoid) reaches them through `parent_biospecimen_id`. Do not repeat them
  on derived rows (D27).
- The type-level fields (`cell_source_type`, `three_d_architecture`,
  `coculture_configuration`, `vendor`, `catalog_number`) are on `Model` (M4),
  not on Biospecimen.
- A co-culture is one Biospecimen row with several `parent_biospecimen_id`
  values. Each value is one input population. The cell type of each parent row
  shows its part in the co-culture. Matrix, medium and device are not parent
  rows: `Material`, `CultureProtocol` and `Device` give them.
- Make a Biospecimen row only for a material that exists. A NAM catalog entry,
  a `Model` row or a protocol does not imply a physical model.

**Reason:** The lot, the passage number and the authentication tests change from
one batch of cells to the next, so they are on the biospecimen and not on
`Model`. FDA C.5 asks for the catalog and batch number, and C.8 asks for the
passage number. NAMO has the authentication method. `main` has none of these
fields.

**Changed in M4 PR 2, not here:** `individual_id` and `tissue` (they stay
required until then), `culture_condition`, `cell_line`, `cellosaurus_id` and the
device columns.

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
slots here changes the copy in the same way. The exception is `cell_line`: M4
PR 2 removes it here, and the copy then comes from `Model` (D58).

### FUSION mapping (D33)

README section 1 gives the class mapping. Slot mappings to the pinned FUSION
version:

- `biological_replicate_group` maps to the FUSION `ReplicateKindEnum` value
  `biological_replicate`.
- `technical_replicate_group` (on files) maps to the FUSION
  `ReplicateKindEnum` value `technical_replicate`.

## Checks

Do the standard checks (README section 2). The Curator diff shows only the
changes in the table above (major version). `IBDBiospecimen` has all the columns
of `Biospecimen` plus `endoscopic_status`.

README section 8, question 1 holds the record check (D50).

## Assumptions

1. IBD submitters change to `IBDBiospecimen` when this PR is released. The
   `endoscopic_status` values move unchanged.
2. Offsets are recorded for each biospecimen, not for each individual. Thus
   biospecimens of one study can use different reference events.

## Open questions

None.
