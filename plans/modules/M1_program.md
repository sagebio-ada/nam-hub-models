# M1 program: Investigation, Studies, Grants, People, Publications, Landscape

**Decisions (README section 4):** D4, D6, D11, D12, D13, D26, D27, D28, D33,
D34, D41, D59

## Scope

The existing portal tables stay, with their names, because they back live
Synapse tables. This module:

1. Adds study-design, metadata licence and de-identification fields to Studies.
2. Binds the free-text institution and funder fields to enums with ROR IDs.
3. Adds the `Investigation` record, which holds the organization of the
   programme. Each Study links to one Investigation (D34).

Do not add a `program` slot (D13 is on hold). M0 PR 2 adds the anchors of
the existing slots.

## Starting point

| Template | Synapse table | Keys |
|---|---|---|
| Studies | syn75404711 | `study_id` |
| Datasets (M2; retired by D39) | syn75404713 | `dataset_id` |
| People | syn75404714 | `investigator_id`; links `study_id`, `grant_id` |
| Grants | syn75404715 | `grant_id` |
| Publications | syn75404744 | `pub_med_id`; links `study_id`, `grant_id`, `nam_id` |
| Landscape | none (form) | `landscape_id` |
| Investigation (new) | none | `investigation_id` |

- The portal reads Studies through the materialized view syn75904610, which
  reads syn75404711.
- `institution` (Studies, People) and `funding_agency` (Studies, Grants)
  are free text and multivalued.
- `funding_agency` has a close mapping to the PR #22 `funder` slot.
  `FunderEnum` gives each funder its ROR ID as `meaning`.
- `disease_focus` uses `DiseaseFocusEnum`, with MONDO, EFO and NCIT terms.
- `FunderEnum` has three values. PR #26 added NCI.
- Publications (PR #19) has `abstract`, `tissue` (`TissueEnum`),
  `dataset_alias` (accessions of the datasets made for the publication) and
  `publication_accessibility` (open access or restricted access). PR #19
  removed `data_type` and `synapse_entity_id`. The live table syn75404744
  has the same column names.

## Changes

One PR. The Curator output changes (major version: values become
constrained).

| Template | Slot | Change | Source and anchor (candidates) | Range |
|---|---|---|---|---|
| Studies | `study_design` (new) | Start with the values that current studies need. | ISA `studyDesignDescriptors`; OBI and EFO study-design terms | enum, grown for each study |
| Studies | `experimental_factor` (new) | Start with the values that current studies need. | ISA Factor; EFO experimental factor terms | enum, multivalued |
| Studies, Investigation, People | `institution` | Bind to a new `InstitutionEnum`. Each value has its ROR ID as `meaning`. Add values for each study (D6a). | ROR; schema.org `affiliation` | enum (multivalued on Studies and People) |
| Grants | `funding_agency` | Bind to `FunderEnum`. Change the close mapping to `funder` into an exact mapping. | ROR (through `FunderEnum`) | enum, multivalued |
| Studies | `institution` | Keep (D59). Change the description to: Institutions that lead the study. | — | `InstitutionEnum`, multivalued |
| Studies | `funding_agency` | Remove. `Grants.funding_agency` gives it through `grant_id`. | — | — |
| Studies | `grant_id` | Make multivalued. Give each funder a Grants row. | FUSION `funded_by` | link → Grants, multivalued |
| Studies | `investigation_id` (new) | Required. The Investigation that the study belongs to. | FUSION `investigation` | link → Investigation |
| Studies | `metadata_license` (new) | Metadata licence of the study (D28). Every record reaches it through `study_id`. | FAIR rubric metric 18 | `LicenseEnum` |
| Studies | `deidentification_type` (new) | Optional. How the human data were de-identified. Values: limited data set, safe harbor, expert determination, pseudonymized, anonymized, other, with the D29 missing values. | MC2 `studyDeidentificationType`; `CDE:14576319` | new `DeidentificationTypeEnum`, multivalued |
| Studies | `deidentification_method` (new) | Optional. The de-identification process and the software used. | MC2 `studyDeidentificationMethodDescription` and `studyDeidentificationMethodSoftware` | text |
| Studies | `dbgap_accession` (new) | Optional. The dbGaP accession of the study as a CURIE, for example `dbgap:phs000123`. | MC2 `studyDbgapAccessionId`; `CDE:11524544` | text, CURIE pattern |

### `Investigation` (new; global `investigation_id`)

One funded center's programme of studies. `class_uri` `OBI:0000066`
(investigation). FUSION and ISA use the same IRI for a study. The exact mappings
keep the two apart: `Studies` maps to `ndhcc:Study` and `isa:study`. Exact
mappings: `ndhcc:Investigation` and `isa:investigation` (D33).

| Slot | Required | Range | Description | Anchor / FUSION slot |
|---|---|---|---|---|
| `investigation_id` | yes | text | Key. Use the `<Institution>-<Program>` prefix that `landscape_id` uses, so that Landscape rows link to the Investigation with no new column. | `landscape_prefix`, `source_identifier` |
| `investigation_name` | yes | text | Name of the programme of studies. | `title` |
| `description` | no | text | (existing slot) | `description` |
| `institution` | yes | `InstitutionEnum` (ROR) | The organization that carries out the investigation. A study can have a different lead institution (`Studies.institution`, D59). | TDC `institution` |
| `consortium_role` | no | new `ConsortiumRoleEnum`: technology development center, data hub, coordinating center, validation partner | The role of the organization in its consortium. | `consortium_role` (values verbatim) |

Grants stay on Studies only (`Studies.grant_id`; FUSION Study `funded_by`).
An investigation reaches its grants through its studies.

- Give each `study_design` and `experimental_factor` value a `meaning` that
  OLS confirms.
- Before this PR merges, map the current `institution` and
  `funding_agency` values in the live tables to the enum values. Update the
  live tables as a separate, approved step.

**Reason for `experimental_factor`:** Studies has no field for the
experimental factors of a study. ISA records them as study factors.

**Reason for the de-identification fields and the dbGaP accession:** NAMHub
will host controlled-access data (D12). dbGaP and CRDC submission need these
values for controlled human data.

**Not changed (D59):**

- `Studies.institution` stays. The lead institution of a study can differ from
  the organization of its investigation, and People does not have a row for
  each study lead.
- `People.grant_id` and `Publications.grant_id` stay. A person or a publication
  can have a grant that is not the grant of its study, so these values do not
  repeat `Studies.grant_id`.
- `Publications.dataset_alias` stays an accession. It also names datasets that
  NAMHub does not hold.
- `Studies.nams_tech_focus` stays free text. `NAMs.nam_kind` (M3) gives the
  controlled value for each NAM.
- `People.email` stays. The People table is not public, and the portal does not
  show it.

**Reason for the enums:** One column holds both the display name and the
ROR ID, as `FunderEnum` does now. A separate ROR column must stay in step
with a multivalued name column, and the two lists can disagree. The PR #22
templates that `FunderEnum` comes from are now on `main`, so
`funding_agency` can use it.

Studies holds the grant and the metadata licence for every dataset and
file of the study. It also holds the lead institution (M0 FAIR field map).

## Checks

- The checks in README section 2.
- The Curator diff shows only these changes:
  - Studies gains `study_design`, `experimental_factor`, `metadata_license`,
    `deidentification_type`, `deidentification_method` and `dbgap_accession`
    (optional).
  - The new `Investigation` template.
  - Studies gains `investigation_id` (required), and loses `funding_agency`.
    `grant_id` becomes multivalued.
  - `institution` becomes an enum on Studies and People.
  - `funding_agency` becomes an enum on Grants.
- README section 8, question 1 holds the check of the `landscape_id` prefix.
- Publications does not change in this module.
- Generate `docs/landscape-dictionary.md` again (`just gen-landscape-dict`,
  PR #27) when a PR changes an enum that Landscape uses.

## Assumptions

1. Changes to optional columns and to values do not break the live Synapse
   tables. The columns of the live tables are managed separately from the
   schema.
2. Each current institution and funder has a ROR record.
3. A study whose design has no OBI or EFO term gets the value "other" until
   a term is found.
4. `landscape_id` is unique across all intake forms, so it is a global key. It
   always starts with an `<Institution>-<Program>` prefix.

## Open questions

None.
