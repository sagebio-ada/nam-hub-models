# M5 individual: Individual, Diagnosis, Treatment (plus `ext_ibd`)

**Decisions (README section 4):** D4, D6, D10, D11, D12, D15, D23, D29, D30,
D33, D60, D62

## Scope

Fix the record templates on `main`, bind their slots to enums, and add two
optional columns to `Individual`. Add no new templates.

## Starting point

`main` has these templates:

- `Individual`: `study_id`, `individual_id`, `species` (NCBITaxon), `sex`,
  `ethnicity` and `reported_ancestry` (free text), `strain`, `genotype`.
- `Diagnosis`: key `study_id` + `individual_id` + `diagnosis`.
  `diagnosis` (`DiagnosisEnum`: IBD diagnoses and healthy control, MONDO
  and NCIT), `age_at_diagnosis`, `age_unit`.
- `IBDDiagnosis` (is_a `Diagnosis`): `aild` (MONDO-anchored, multivalued).
  It is in `ext_ibd.yaml` after M0 PR 1.
- `Treatment`: key `study_id` + `individual_id` + `therapeutic_agent`.
  `therapeutic_agent` (`TherapeuticAgentEnum`, NCIT),
  `therapeutic_response`, `therapeutic_response_criteria`,
  `therapeutic_drug_level`, `therapeutic_drug_level_unit` (free text).

Enum terms on `main`:

- `SexEnum`: male and female (PATO). "unknown" has no term.
- `AgeUnitEnum` and `TimeUnitEnum`: UO. "days post-conception" has UO "day"
  as a `broad_mappings` term.
- `TherapeuticResponseEnum`: no terms. OLS has no term for responder or
  non-responder.

## Changes

One PR. The Curator output changes (major version: a value changes).

| Element | Change | Anchor (candidate) |
|---|---|---|
| `SexEnum` | Keep "unknown" and give it its term. Add "not reported" and "not applicable" from the shared set (D29). M0 PR 3 adds them. Reason: "unknown" (not known or not determined) and "not reported" (not given by the submitter) are different gaps. | `NCIT:C17998`, `NCIT:C43234`, `NCIT:C48660` |
| `ethnicity` | Bind to an enum, with the D29 missing values. | OMB 1997 categories (D60): `NCIT:C17459` Hispanic or Latino, `NCIT:C41222` Not Hispanic or Latino |
| `race` (new, optional) on `Individual` | New `RaceEnum`, multivalued, with the D29 missing values. Multivalued, because the OMB 1997 standard lets a person select more than one. Reason: GDC, dbGaP and C2M2 have the field. | OMB 1997 categories (D60): `NCIT:C41259` American Indian or Alaska Native, `NCIT:C41260` Asian, `NCIT:C16352` Black or African American, `NCIT:C41219` Native Hawaiian or Other Pacific Islander, `NCIT:C41261` White |
| `strain_rrid` (new, optional) on `Individual` | The RRID of the animal strain (for example an IMSR or MGI record). Pattern `^RRID:\S+$`. `strain` keeps the name. | Research Resource Identifier |
| `individual_id` | Change the description from "donor/patient" to "donor, patient or animal" (D62). The template holds animals too. | — |
| `reported_ancestry` | Bind to an enum, with the D29 missing values. Add values for each dataset. | HANCESTRO |
| `DiagnosisEnum` | Keep the generic name. Add values for each dataset, as `TissueEnum` does. Move the IBD-only usage guidance out of the descriptions. Reason: a generic enum must not carry guidance for one disease. M4 reuses the enum for `modeled_disease` on `Model`; `diagnosis` keeps the donor role (D30). | MONDO; healthy control stays NCIT |
| `therapeutic_drug_level_unit` | Change from free text to a new `ConcentrationUnitEnum`. Use the same value names as the concentration values of `DoseUnitEnum` (PR #23). It is a separate enum, because a drug level has no unit such as MOI or milligram per kilogram. | UO (for example microgram per milliliter) |
| `TherapeuticResponseEnum` | Record the values as NAMHub-minted in the decision log. | — |
| `TherapeuticAgentEnum` | Rename to `AgentEnum` and make it the shared agent vocabulary. M8 `TestArticle` uses it for test articles, and some of them are chemicals that are not drugs. The Treatment column and its values do not change. Add CHEBI and PubChem `exact_mappings` where they exist. | NCIT (on `main`), CHEBI |
| Treatment descriptions | Move usage guidance (for example "add agents as datasets need them") to the decision log. | — |

M0 PR 2 adds the anchors of the classes and the other slots.

### FUSION mapping (D33)

README section 1 gives the class mappings. Slot mappings to the pinned FUSION
version:

- `observation_kind` is diagnosis for the diagnosis templates and therapy for
  `Treatment`.
- `age_at_diagnosis` maps to `age_at_event`.
- `diagnosis` maps to `observed_value`.

## Checks

Do the standard checks (README section 2). The Curator diff shows only these
changes:

- `Individual`: `sex` gains missing values. `ethnicity` and
  `reported_ancestry` become enums. `race` and `strain_rrid` are new optional
  columns.
- `Diagnosis` and `IBDDiagnosis`: descriptions change.
- `Treatment`: the unit becomes an enum. Descriptions change.

## Assumptions

1. Migration (README section 2, live data): existing rows in datasets that are
   already ingested can be re-mapped by hand to the new `sex` value and to the
   `ethnicity` and `reported_ancestry` enums.
2. Animal comparator Individuals (D10) need only `species`, `strain`,
   `strain_rrid`, `genotype` and `sex`.

## Open questions

None.
