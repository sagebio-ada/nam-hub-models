# M11 governance: access requirements and data use

**Decisions (README section 4):** D4, D11, D12, D27, D33, D39, D47, D57

## Scope

Model the Synapse access requirements (ARs). Reuse the MC2 governance
module. D12 says that NAMHub will host controlled-access data, so the
AccessRequirement record is needed. NAMHub records the ARs only. It does not
assign ARs from annotations (D57).

## Starting point

- `NAMs` has `access_type` (`AccessTypeEnum`), `access_requirements` (free
  text), `data_use_modifiers` (`DataUseModifierEnum`, 22 DUO terms),
  `acknowledgement_statements` and `license` (`LicenseEnum`, SPDX).
- `NAMPortalDataset` has `access_type` (required), `conditions_of_access`,
  `data_use_modifiers` and `license` (required).
- The MC2 `modules/governance/` module has three templates:
  - `AccessRequirement`: `AccessRequirement_id` (the numeric ID of the
    Synapse AR), `contributorName`, `contributionDate`, `StudyKey`,
    `entityIdList`, `dataUseModifiers`.
  - `Resource`: annotation keys and values that activate an AR, and a
    registered schema URL.
  - A governance `Study`: de-identification type and method, dbGaP
    accession, index date, and participant and sample counts.

## Changes

One PR, after M10 PR 2, because the file columns need `File.dataset_id`. Release
it together with M10 PR 2 to PR 4 (one major version). Put the new template
in `modules/governance.yaml`. Put `access_requirement_id` and
`data_use_modifiers` in `core.yaml` (M0 PR 1 rule).

| Element | Change | Source and anchor (candidate) |
|---|---|---|
| `AccessRequirement` (new template) | Slots: `access_requirement_id` (Synapse AR ID; global), `contributor_name`, `contribution_date`, `study_id` and `data_use_modifiers` (reuse the slot and enum): the terms of this AR. | MC2 `AccessRequirement` (names in NAMHub snake_case); Synapse AR |
| `access_requirement_id` link (new, multivalued) on NAMPortalDataset and NAMs | Multivalued, because Synapse allows more than one AR on an entity. | MC2 `AccessRequirementKey` |
| NAMPortalDataset | `data_use_modifiers` and `conditions_of_access` stay. They are the source of the data use terms (D57). | GA4GH DUO |
| `data_use_modifiers` (new) on `File` | Optional, multivalued. A copy (D57). M10 gives its source. | GA4GH DUO |
| `access_requirement_id` (new) on `File` | Optional, multivalued. Fill it only when the AR of the file differs from the AR of its dataset. | MC2 `AccessRequirementKey` |

M3 removes the access columns of `NAMs`.

### FUSION mapping

README section 1 gives the class mapping. `data_use_modifiers` maps to
`duo_terms`, and `NAMs.access_requirement_id` maps to `access_condition`, in the
pinned FUSION version (D33).

Do not copy the MC2 `entityIdList`. Synapse stores the entities of each AR,
and the dataset rows hold the link (one direction, README section 2).

## Checks

- The checks in README section 2.
- The Curator diff shows only the changes in the table above.

## Assumptions

1. Access requirements are made in Synapse first and recorded here by ID, as
   in MC2. NAMHub does not make ARs from this table. For this
   reason, the MC2 `Resource` template is not copied.
2. M1 adds the de-identification fields and the dbGaP accession of the MC2
   governance `Study` to the NAMHub Studies template.

## Open questions

None.
