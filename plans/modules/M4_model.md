# M4 model: models, devices and in silico models

**Decisions (README section 4):** D2, D4, D6, D8, D10, D11, D24, D27, D30, D33, D35, D36, D40, D43, D44, D45, D46, D49, D50, D53

## Scope

1. Extend the `Model` record on `main` with the type-level descriptors of a
   model (FDA C.5 and NAMO fields, and the modeled descriptors moved from
   NAMs). Link it to its protocols, materials and devices (D43).
2. Record each cell line as a `Model` row (D45).
3. Add the FDA C.8 and NAMO instance fields to Biospecimen for in vitro
   model rows.
4. Add `CultureProtocol` (FDA C.8 and C.9 run conditions) and `Device`
   (FDA C.9, D46).
5. Add `InSilicoModel`.
6. Confirm that Individual and Biospecimen cover animal models.

Test datasets and performance values belong to M9 (D17). M9 PR 3 adds
`tuning_dataset_id`, `pretraining_dataset_id` and `pretrained_model_source`
to `InSilicoModel`.

This module runs after M6 and M7. M4 and M6 both edit
`modules/biospecimen.yaml`. M6 changes existing slots. M4 adds new slots.
`Model` is in `modules/model.yaml` (M0 PR 1). Put `Device` and
`InSilicoModel` in the same file. Put `CultureProtocol` in
`modules/protocol.yaml`, next to `Protocol`, so that no module imports
another module. Put slots that more than one file uses (`vendor`,
`catalog_number`, `lot_number`, `device_id`, `material_id`) in `core.yaml`
(M0 PR 1 rule).

## Starting point

`Model` on `main` (PR #23) is one row for each in vitro model: a cell line,
differentiated cells, an organoid or an engineered tissue. It is not scoped
to a study. It has these slots:

- `model_id` (global key), `model_name`, `individual_id` (the donor) and
  `model_type` (`BiospecimenTypeEnum`). All four are required.
- `cell_line`, `cellosaurus_id`, `culture_condition` (free text).
- `protocol_reference`: a CURIE or URL of the publication or protocol.
- `parent_model_id`: the model that this one was derived from (one value).

The Biospecimen template on `main` holds these slots:

- `biospecimen_type`: tissue, primary cells, cell line, in vitro
  differentiated cells, organoid, engineered tissue, other.
- `model_id`: the model that the biospecimen belongs to.
- `tissue` (UBERON, multivalued), `cell_type` (CL, multivalued),
  `cell_line`, `cellosaurus_id`. `cell_line` applies only when the
  biospecimen has no `Model`.
- `culture_condition` (free text), `culture_duration` and its unit.
- `parent_biospecimen_id` (multivalued).
- `individual_id` (required).

Individual holds `species`, `strain` and `genotype`.

`main` has no record for a device or for a culture material.

## Changes

### PR 1a: extend `Model`

One `Model` row serves many NAMs and many biospecimens (D27, D36). FUSION
(NDHCC) LinkML model, version 1.2.0-wave2r4: `ModelSystem` (a NAM system).
Exact mapping `ndhcc:ModelSystem`. Broad mapping `OBI:0001876` (cell
culture). NAMHub keeps the name `Model` from `main` (D43).

Existing slots:

| Slot | Required | Change | Anchor / FUSION slot |
|---|---|---|---|
| `model_id` | yes | None. | ndhcc `source_identifier` |
| `model_name` | yes | None. | ndhcc `title` |
| `model_type` | yes | None. | ndhcc `system_kind` (close) |
| `individual_id` | no | Make optional (D49). It keeps one value. It names the donor together with `study_id`. | No NDHCC slot |
| `parent_model_id` | no | Make multivalued. A co-culture model has one parent for each input model. | `prov:wasDerivedFrom`; no NDHCC slot |
| `cell_line`, `cellosaurus_id` | no | Change the description: fill them on the row of the cell line only (D45). | Cellosaurus; no NDHCC slot |
| `culture_condition` | no | None in this PR (open question 1). | No NDHCC slot |
| `protocol_reference` | no | Replace with `protocol_id`. | — |

New slots:

| Slot | Required | Range | Description | Anchor / FUSION slot |
|---|---|---|---|---|
| `description` | no | text | Reuse the shared slot. | ndhcc `description` |
| `study_id` | no | link → Studies | The study whose Individual record holds the donor (D49). Fill it when `individual_id` has a value. It does not limit the model to that study: `model_id` stays global. | No NDHCC slot |
| `species` | yes | `SpeciesEnum` (NCBITaxon), multivalued (moved from NAMs) | Species of the cells. It is on `Model` because a model can combine species, and `individual_id` names one donor. | ndhcc `origin_species` |
| `tissue` | no | `TissueEnum` (UBERON), multivalued (moved from NAMs) | Tissue that the model represents (modeled role, D30; FDA section B). Not the origin of its cells. | ndhcc `tissue` |
| `cell_type` | no | `CellTypeEnum` (CL), multivalued (moved from NAMs) | Cell types in the model (input role, D30). | ndhcc `cell_types` |
| `modeled_disease` | no | `DiagnosisEnum` (MONDO), multivalued (moved from NAMs) | Disease state that the model represents (D30). Not the donor diagnosis, which is on Diagnosis. | No NDHCC slot (close: CoU `disease_or_use_area`) |
| `modeled_phenotype` | no | New `PhenotypeEnum` (HP or MP), grown for each NAM (D6a); multivalued (moved from NAMs) | Phenotypes that the model is built to reproduce (D30). | No NDHCC slot |
| `biological_organization_level` | no | NAMO enum (mapping) (moved from NAMs) | Level of biological organization that the model represents. | No NDHCC slot |
| `cell_source_type` | no | enum (CL and EFO meanings) | FDA C.5 (primary, immortalized, stem-cell-derived); NAMO `cell_source` mapping. | ndhcc `derivation` |
| `genotype` | no | text (existing slot of Individual) | Genetic modification of the model, for example a knockout made in a cell line. The genotype of the donor stays on Individual. | No NDHCC slot |
| `three_d_architecture` | no | enum | NAMO `three_d_architecture`. | ndhcc `geometry` |
| `coculture_configuration` | no | enum (direct contact, transwell, conditioned medium, …) | NAMO `coculture_configuration`. | No NDHCC slot |
| `vendor` | no | text | Vendor of a commercial model or cell line. FDA C.5. schema.org `manufacturer` (close). | No NDHCC `ModelSystem` slot (Device has `vendor`) |
| `catalog_number` | no | text | Vendor catalog number. FDA C.5. schema.org `productID`. | ndhcc ReagentFacts `catalog_number` (close) |
| `protocol_id` | no | link → Protocol, multivalued | The protocols that derive and grow the model (M7). Replaces `protocol_reference`. | ndhcc Process `executes_protocol` (close) |
| `material_id` | no | link → Material, multivalued | The materials that are part of the model: matrix, hydrogel, scaffold, coating (M7, D44). | ndhcc `matrix_or_scaffold` (close) |
| `device_id` | no | link → Device, multivalued | The device types in which the model is grown (PR 2, D46). | No NDHCC `ModelSystem` slot |

PR 2 adds `device_id`. The anchors are candidates until the OLS check.
NAMs and Assay link to `Model` with `model_id` (M3, M2).

Rules:

- **Cell line (D45).** Each cell line is one `Model` row with `model_type`
  cell line. It holds `cell_line`, `cellosaurus_id`, the donor, the vendor
  and the catalog number. An organoid or another model made from the line is
  a separate row. It names the line in `parent_model_id` and leaves
  `cell_line` and `cellosaurus_id` blank.
- **Donor (D49).** `study_id` and `individual_id` together name one
  Individual row. Leave both blank when the model has several donors or no
  known donor. A co-culture or a derived model reaches its donors through
  `parent_model_id`.
- **Engineered line.** A line made by genetic modification of a different
  line is a new row. `genotype` gives the modification. `parent_model_id`
  names the unmodified line.
- **Purchased model.** Record `vendor` and `catalog_number` once, on the
  row of the purchased item. A model made from it reaches them through
  `parent_model_id`. A biospecimen reaches them through `model_id`. Do not
  repeat them on Biospecimen rows (D27).
- **Materials.** `Model.material_id` names only the materials that are part
  of the model. The protocols of the model name the materials that they
  use, for example the medium (M7). The lots that one biospecimen used are
  on that biospecimen (M6, D50).

Before this PR merges, do these steps on the live `Model` rows as a
separate, approved step:

1. Make one `Protocol` or `CultureProtocol` row for each
   `protocol_reference` value. Change a PubMed CURIE to its URL.
2. Make one `Model` row for each cell line, and set `parent_model_id` on
   the models made from it.
3. Fill `species`.
4. Fill `study_id` on each row that has an `individual_id` (D49).

**Reason:** The descriptors of a model are the same for every biospecimen
and every NAM that uses it. One row stores them once (D27). `main` already
has this row, and files and biospecimens link to it. A second record for the
model type would repeat most of its slots.

### PR 1: Biospecimen model fields

All slots are optional (D2). The anchors are candidates until the OLS check.

Fields of the model instance:

| Slot | Source and anchor | Range |
|---|---|---|
| `model_id` | On `main`. No change. Blank for tissue and for primary cells taken from an individual. Do not use IAO "is about": a biospecimen is not an information entity (M0 open question 2c). | `model_id` |
| `lot_number` | FDA C.5. `IAO:0000132` (lot number). | text |
| `passage_number` | FDA C.8; NAMO `passage_range` (close mapping) | integer |
| `authentication_method` | NAMO `authentication_method` | enum, multivalued (STR profiling, mycoplasma testing, species verification; OBI and NCIT meanings) |
| `device_id`, `device_lot_number` | PR 2 adds them. | see PR 2 |

The fields `cell_source_type`, `three_d_architecture`,
`coculture_configuration`, `vendor` and `catalog_number` are not on
Biospecimen. They are on `Model` (PR 1a). Record `lot_number` and
`authentication_method` on the row of the source material (for example the
vial of the cell line). A derived row (for example an organoid) reaches them
through `parent_biospecimen_id`. Do not repeat them on derived rows (D27).

A co-culture is one Biospecimen row with several `parent_biospecimen_id`
values. Each value is one input population. The cell type of each parent
row shows its part in the co-culture. Matrix, medium and device are not
parent rows: `Material`, `CultureProtocol` and `Device` give them.

Make a Biospecimen row only for a material that exists. A NAM catalog entry,
a `Model` row or a protocol does not imply a physical model.

**Reason:** The lot, the passage number and the authentication tests change
from one batch of cells to the next, so they are on the biospecimen and not
on `Model`. FDA C.5 and C.8 ask for them. `main` has none of these fields.

### PR 2: `CultureProtocol` and `Device`

`CultureProtocol` (is_a `Protocol`, M7) holds the culture parameters once
for every model and biospecimen that uses the protocol. A model and a
biospecimen name it with `protocol_id` (PR 1a, M6).

| Slot | Source and anchor | Range |
|---|---|---|
| `culture_medium`, `serum`, `antibiotics`, `growth_factors`, `incubator_conditions` | FDA C.8. The composition and the concentrations as used. | text |
| `material_id` | Inherited from `Protocol` (M7). The products that the protocol uses, with vendor and catalog number. | link → Material, multivalued |
| `flow_rate` and unit, `shear_stress` and unit, `mechanical_stimulation_type` | FDA C.9; NAMO `MicrofluidicDesign`, `MechanicalStimulation` | float and UO unit enums; enum |

The coating of the culture surface (FDA C.8) and the matrix composition
(NAMO `matrix_composition`) are `Material` rows (M7). Thus there is no
`surface_coating` slot and no `matrix_composition` slot.

A differentiation protocol is a `CultureProtocol` row with `protocol_type`
differentiation. Its name, link and `parameters_description` describe the
method. Thus there is no `differentiation_method` slot. Map NAMO
`differentiation_method` to `Protocol` (close mapping).

`Device` (new; global `device_id`, D11; M0 open question 1): one row for
each type of engineered device that hosts a model (FDA C.9). Examples: an
organ chip, a culture insert, a multiwell plate, a microelectrode array, a
bioreactor. Exact mapping `ndhcc:Device`. Broad mapping `COB:0001300`
(device).

| Slot | Required | Source |
|---|---|---|
| `device_id` | yes | Key |
| `device_type` | yes | FUSION `device_type`. New enum: microphysiological chip, culture insert, multiwell plate, microelectrode array, bioreactor, other. Candidates: `OBI:0001046` (bioreactor), `BAO:0000508` (microplate). |
| `vendor`, `catalog_number` | no | Reuse the PR 1a slots |
| `device_model` | no | FDA C.9 |
| `device_material`, `membrane_type`, `membrane_pore_size` and unit | no | FDA C.9; NAMO `MicrofluidicDesign`. `device_material` is the material of the device, for example PDMS. |
| `leachables_assessment`, `compound_adsorption_assessment`, `biocompatibility_assessment` | no | FDA C.9 |

Two boundaries apply:

- A membrane or a surface that is part of the device is on `Device`. A
  matrix, hydrogel, scaffold or coating that the submitter adds is a
  `Material` (D44). NAMHub has no separate substrate record.
- An instrument that only makes a measurement (for example a sequencer) is
  not a `Device`. The file templates record it (`sequencing_platform`).

Add to `Model` (optional, multivalued): `device_id`.

Add to Biospecimen (optional):

- `device_id`: the device type in which the model grew. Fill it only when
  the `Model` row names no device or more than one device (D27).
- `device_lot_number`: the lot of that device (`IAO:0000132`). It is a
  separate slot from `lot_number`, which gives the lot of the source cells.

Bind units to UO. Do not carry over the NAMO ISO 10991 mappings (README
section 2, source rule).

**Reason:** Many biospecimens share one culture protocol and one device
type. A `CultureProtocol` row and a `Device` row store their values once
(D27). The device lot changes for each use, so it stays on Biospecimen. A
record for chips only would leave out plates, inserts, electrode arrays and
bioreactors, which also host models. FUSION has one `Device` class for all
of them.

### PR 3: `InSilicoModel`

Keys: `in_silico_model_id` (study-scoped), `study_id` and `nam_id`.

| Group | Slots | Source |
|---|---|---|
| Form | `model_form` (required): first-principles or mechanistic, data-driven, or hybrid. This value decides which FDA credibility guidance applies in M9. | D9 |
| Description | `computational_method`, `governing_equations_description`, `parameter_source_description`, `numerical_methods` | FDA CDRH 2023, Appendix 2 |
| Software | `software_platform`, `software_version`, `model_version`, `software_qa_description` | FDA CDRH 2023; FDA AI draft, step 4 (quality assurance and version tracking) |
| Scope | `prediction_scope`, `quantities_of_interest` | FDA CDRH 2023 |
| Data | `training_dataset_id`, `calibration_dataset_id`. Both are multivalued, map to `prov:used`, and accept a Synapse ID, a CURIE or a URL (README section 2). | FDA AI draft, step 4 |
| Data-driven description | `model_inputs`, `model_outputs`, `model_architecture` (NAMO `ml_algorithm` as a close mapping), `model_features`, `feature_selection_method`, `loss_function`, `modeling_approach_rationale`, `learning_methodology`, `training_hyperparameters`, `overfitting_control`, `ensemble_methods`, `output_calibration` | FDA AI draft, step 4 |

Code and containers link through `SoftwareArtifact` records. Output files
link back through `in_silico_model_id`. Both are in the in silico outputs
and code family plan (README section 6). Do not add `in_silico_model_id` to
the `File` base class: sequencing files do not use it.

### Animal models (D10)

Add no new template.

- An animal is an Individual of a non-human species with `strain` and
  `genotype`.
- The samples of the animal are Biospecimens.
- In vivo dosing is an M8 Exposure on the Individual.
- A comparator animal dataset links through
  `CredibilityEvidence.comparator_dataset_id` (M9, D40).

### FUSION mapping (D33)

Source: the FUSION (NDHCC) LinkML model, version 1.2.0-wave2r4.

- `Model` is an exact mapping to `ndhcc:ModelSystem`.
- `Device` is an exact mapping to `ndhcc:Device`.
- `CultureProtocol` is an exact mapping to `ndhcc:ProtocolVersion`.
- `InSilicoModel` is a close mapping to `ndhcc:Software`.
- The slot mappings of `Model` are in the PR 1a tables.

## Checks

Do the standard checks (README section 2).

- PR 1a changes `Model`: it adds the new columns, makes `parent_model_id`
  multivalued, makes `individual_id` optional and removes
  `protocol_reference` (major version).
- PR 1 adds optional Biospecimen columns.
- PR 2 adds two templates, and the optional `device_id` column on `Model`
  and the optional `device_id` and `device_lot_number` columns on
  Biospecimen.
- PR 3 adds one template.
- README section 8, question 1 adds: each `parent_model_id` names an
  existing row, a row with `cell_line` or `cellosaurus_id` has
  `model_type` cell line, and a row with `individual_id` has a `study_id`
  and names an existing Individual row of that study.

## Assumptions

1. Synapse Curator accepts a Biospecimen template with more optional
   columns (`lot_number`, `passage_number`, `authentication_method`,
   `device_id`, `device_lot_number`). Tissue-only datasets stay usable.
2. A cell line from a vendor has an Individual row when its donor is known.
   The donor row holds `species` and, where Cellosaurus gives them, `sex` and
   age. A model with no single known donor has no Individual row, and its
   biospecimens leave `individual_id` blank (D49, D53).
3. The fields that D8 requires for in vitro models (`cell_source_type`
   and `catalog_number` on the `Model` row, and `lot_number` on the
   source Biospecimen row) and the data-driven fields of
   `InSilicoModel` stay optional in the schema. Curator cannot enforce a
   conditional requirement. README section 8, question 1 covers the check.
4. The live `Model` rows are few, so the four steps in PR 1a can be done
   by hand.

## Open questions

1. `culture_condition` (free text, on Model and Biospecimen) repeats what a
   `CultureProtocol` row holds. Remove it from both (D27)? The change is
   breaking, and datasets in ingestion use the slot. Recommendation: map the
   existing values to `CultureProtocol` rows, then remove the slot in this
   PR.
2. Must `Material` hold mechanical properties, for example the stiffness of
   a hydrogel? No template on `main` asks for this value. Recommendation:
   no. Record it in `composition` until a dataset needs to filter on it.
3. Is `Model` also the record for an in vivo animal model type (strain,
   genotype), or do animals stay only on Individual (D10)? The description
   on `main` says "in vitro model". Recommendation: animals stay on
   Individual.

README section 8, question 1 (conditional checks) and M0 open question 1
(scope of `device_id`) also apply.
