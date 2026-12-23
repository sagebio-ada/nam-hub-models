# M8 exposure: TestArticle, Exposure, reference compounds

**Decisions (README section 4):** D4, D6, D10, D11, D24, D27, D29, D30, D33, D37, D44, D47, D48

## Scope

Record what was applied to a model or an animal, when, at what dose, by
which route, and as which control (FDA NAM guidance C.1 and C.7). An
exposure can be a chemical, a biological agent, a genetic perturbation or a
physical stimulation. Record the reference compounds
that benchmark a NAM (FDA C.7).

This module runs after M4, M5, M6 and M7. It reuses the shared agent enum
(M5) and `timepoint_reference_event` (M6).

## Starting point

`main` has an `Exposure` template (PR #23). It has one row for each exposure
of a biospecimen. The key is `study_id` + `biospecimen_id` +
`exposure_order`. Its other slots are `exposure_agent` (required text),
`exposure_type` (required), `exposure_dose`, `exposure_dose_unit`,
`exposure_start`, `exposure_duration` and `exposure_time_unit`.

- `ExposureTypeEnum` has seven values and `DoseUnitEnum` has seven values.
  None has a term.
- Every file template has an `exposure_agent` column. It is a copy of the
  values of the exposures of the file's biospecimens (D47).
- `main` has no record for a test article or a reference compound, no
  control role, and no in vivo exposure.

## Changes

One PR adds three templates and extends `Exposure`, in
`modules/exposure.yaml` (D48). The Curator output changes (major version: a
key changes). The anchors are
candidates until the OLS check.

### `TestArticle` (new; global `test_article_id`)

| Slot | Source and anchor | Range |
|---|---|---|
| `test_article_id` | Key | string |
| `test_article_name` | schema.org `name` | text |
| `agent` | The shared agent enum from M5 (NCIT, with CHEBI and PubChem mappings) | enum, grown for each dataset |
| `chebi_id` | CHEBI (D6b) | pattern `^CHEBI:\d+$` |
| `pubchem_cid` | PubChem compound ID (C2M2 uses PubChem for substances) | pattern `^\d+$` |
| `dtxsid` | EPA CompTox DSSTox substance ID, the usual ID for toxicology chemicals | pattern `^DTXSID\d+$` |
| `description` | Reuse the shared slot | text |
| `preparation`, `storage`, `vehicle` | FDA C.1 (test substance preparation and storage) | text |

Fill `agent` when the substance is in the enum. Otherwise fill one of
`chebi_id`, `pubchem_cid` or `dtxsid`. One identifier is enough (D27). A
genetic perturbation (for example an siRNA or a guide RNA) is a
`TestArticle` with a name and a description.

A `TestArticle` is an input (D30). The analytes that an assay measures are
observed values and belong to the assay file templates.

### `Exposure` (extend the template on `main`)

One row for each agent or stimulation applied to one biospecimen or animal,
in the order applied.

Existing slots (all stay, with their names):

| Slot | Change |
|---|---|
| `study_id`, `exposure_order` | None. They stay required and part of the key. |
| `biospecimen_id` | In vitro: the biospecimen that received the agent. Not required, because an in vivo row names `individual_id`. |
| `exposure_agent` (required, text) | None. It is the display name of the agent, and the files copy it (D47). When the row names a `test_article_id`, it equals the `test_article_name` of that row. For a physical stimulation it names the stimulation, for example "cyclic stretch". |
| `exposure_type` (required) | Keep the seven values (growth factor or cytokine, small molecule, overexpression, knockdown, knockout, co-culture, other). Add biological agent and physical stimulation. ISA treatment. |
| `exposure_dose`, `exposure_dose_unit` | Add UO mass-per-body-mass units to `DoseUnitEnum` for in vivo doses (for example milligram per kilogram). FDA C.1 |
| `exposure_start`, `exposure_duration`, `exposure_time_unit` | None. FDA C.1; UO. `exposure_start` counts from the first day of the culture, unless `timepoint_reference_event` names a different event. |

New slots (all optional):

| Slot | Source and anchor | Range |
|---|---|---|
| `individual_id` | In vivo: the animal that received the dose (D10). It joins the key. | `individual_id` |
| `test_article_id` | The article that was applied, when its preparation, vehicle or chemical ID matters | `test_article_id` |
| `timepoint_reference_event` | Reuse the M6 slot. The event that `exposure_start` counts from. Blank means the first day of the culture. | enum |
| `route_of_administration` | In vivo route; NCIT route terms | enum (for example oral, intravenous, subcutaneous, inhalation), with the D29 missing values |
| `dosing_frequency` | FDA C.1 | text |
| `control_role` | FDA C.7; OBI and BAO control terms. Values from the FUSION (NDHCC) LinkML model, version 1.2.0-wave2r4, `ControlKindEnum` (D37). A blank value means a test exposure. | enum: negative_control, positive_control, vehicle_control, untreated_control, reference_material, spike_in, blank, calibration_standard |
| `control_justification` | FDA C.7 | text |
| `protocol_id` | The treatment protocol (M7), with `protocol_type` treatment. For a physical stimulation it holds the stimulation parameters. | `protocol_id` |

The key becomes `study_id` + `biospecimen_id` + `individual_id` +
`exposure_order`. Do not add an `exposure_id`: the composite key names the
row, and a file reaches its exposures through `biospecimen_id`.

**Co-culture.** Use an `Exposure` row with `exposure_type` co-culture when
the biospecimens of an experiment differ in the co-culture. When the
co-culture defines the model, use `parent_model_id` and
`coculture_configuration` on `Model` (M4).

**Growth factors and media.** The M7 rule "material or test article" says
when a substance is an `Exposure` and when it is a `Material`.

ISA anchor: a treatment Process with this row as its parameter values, and
a FactorValue on the Sample. C2M2 anchor: `biosample_substance` (in vitro)
and `subject_substance` (in vivo).

Readout files do not hold dose, order or timing. The `exposure_agent` column
on files is a copy for filters (D47).

### `ReferenceCompoundSet` (new; global `reference_compound_set_id`)

A set is a list of compounds with known outcomes that benchmark a NAM (FDA
C.7). The ID is global, because one set can benchmark NAMs in many studies.

| Slot | Source | Range |
|---|---|---|
| `reference_compound_set_id` | Key | string |
| `reference_compound_set_name` | — | text |
| `source_reference` | The publication or guideline that gives the set (DOI or URL) | uri |

**Reason for a separate set template:** The name and the source belong to
the set. One row for each set stores them once (D27).

### `ReferenceCompound` (new; key `reference_compound_set_id` + `test_article_id`)

One row for each compound in a set (a link record, M0 key conventions).

| Slot | Source | Range |
|---|---|---|
| `reference_compound_set_id` | The set | `reference_compound_set_id` |
| `test_article_id` | The compound | `test_article_id` |
| `expected_outcome` | FDA C.7. The known result of this compound for the endpoint of the set | text |

M9 `CredibilityEvidence` links to `reference_compound_set_id`.

**Reason for one row per compound:** Each compound has its own expected
outcome. M9 compares the NAM result with the expected outcome for each
compound. A single description for the whole set cannot hold this.

## Checks

Do the standard checks (README section 2). The PR adds three templates. The
Curator diff of `Exposure` shows only the new optional columns, the new enum
values, and `biospecimen_id` as optional. Existing `Exposure` rows stay
valid.

- `control_role` holds only the listed values. A blank value is valid and
  means a test exposure.

## FUSION mapping

Add these rows to `docs/mappings.sssom.tsv` (D31, D33). The target is the
FUSION (NDHCC) LinkML model, version 1.2.0-wave2r4.

| NAMHub record | FUSION class | Relation |
|---|---|---|
| `TestArticle` | the `agent` of `ndhcc:Exposure` (a `ControlledValue` bound to CHEBI, with `dsstox_id`) | close |
| `Exposure` | `ndhcc:Exposure` when `exposure_type` is growth factor or cytokine, small molecule or biological agent; `ndhcc:Intervention` for the other types | close |
| `ReferenceCompoundSet`, `ReferenceCompound` | `ndhcc:ReferenceOrComparator` (a reference chemical set) | broad |

| NAMHub slot | FUSION slot |
|---|---|
| `exposure_agent` | `agent` (close) |
| `exposure_dose` | `dose` |
| `exposure_duration` | `duration` |
| `route_of_administration` | `route` |
| `vehicle` | `vehicle` |
| `dtxsid` | `dsstox_id` |
| `chebi_id` | `agent` (`maps_to`) |

FUSION has no `test` value in `ControlKindEnum`. For this reason a blank
`control_role` means a test exposure.

## Assumptions

1. An Exposure row names exactly one of `biospecimen_id` and
   `individual_id`. Curator cannot enforce this. README section 8, question
   1 covers the check.
2. A mixture (several articles in one exposure) is several Exposure rows
   with the same biospecimen or individual and the same `exposure_start`.
   Exposures in sequence have different `exposure_start` values. Each row
   has its own `exposure_order`.

## Open questions

1. Draft PR #28 adds `exposure_role` (test agent, vehicle, positive control)
   to `Exposure`. It has the same purpose as `control_role`. If PR #28
   merges, use one slot. Recommendation: keep the name on `main` and use the
   FUSION values (D37).
