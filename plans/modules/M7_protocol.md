# M7 protocol: Protocol and Material

**Decisions (README section 4):** D4, D11, D24, D26, D27, D33, D43, D44, D50,
D51, D56

## Scope

1. Add a `Protocol` record. Each protocol is stored once, with its type,
   version, link and parameters. Rows that used a protocol name it with
   `protocol_id` (D24, D27).
2. Add a `Material` record. Each product or preparation that a protocol uses
   or that is part of a model is stored once, with its type, vendor, catalog
   number and lot. Rows name it with `material_id` (D44).

This module adds the two templates and the link from SOP documents. Each user
module (M3, M4, M6, M8, M10) adds its own `protocol_id` and `material_id`
links. `../manifests/keys_and_links.csv` lists them.

## Starting point

- `Sequencing` (all levels) has `protocol_link` (uri): "Link to the
  protocol used to prepare and sequence the library."
- Level 2 and above record their processing step in `workflow_name` and
  `workflow_version` (both required), `workflow_link` and
  `workflow_parameters_description`.
- `SupportingFile` has the `supporting_file_type` value `protocol`
  (`OBI:0000272`).
- `Model` has `protocol_reference`: a CURIE or URL of the publication or
  protocol that the model is derived by (PR #23).
- No template holds the type, version or parameters of a protocol.
- No template holds the vendor, catalog number or lot of a culture material.
  The only reagent on a template is `antibody` on the ChIP-seq files
  (PR #30). It holds the vendor, catalog number and lot in one text value.

## Changes

Two PRs. PR 1 adds `Material`. PR 2 adds `Protocol`, which links to it. Put
the templates in new files, `modules/material.yaml` and
`modules/protocol.yaml`. Put `material_id`, `protocol_id` and
`biocompatibility_assessment` in `core.yaml`, because several modules use them
(M0 PR 1 rule). The Curator output changes
(minor version: new templates and one optional column).

### PR 1: `Material` (new; global `material_id`)

One row for each non-cellular product or preparation that is used to make,
grow or measure a model. FUSION has no separate class: its `ReagentFacts`
holds the same values on each process (close mapping).

| Slot | Required | Source and anchor (candidate) | Range |
|---|---|---|---|
| `material_id` | yes | Key. Global, because studies share products (D11). | string |
| `material_name` | yes | schema.org `name` | text |
| `material_type` | yes | See the values below. | new enum |
| `description` | no | Reuse the shared slot | text |
| `composition` | no | What the material is made of, for a matrix, a medium or an in-house preparation. NAMO `matrix_composition` (close); FDA C.8 | text |
| `mechanical_properties` | no | The mechanical properties of a matrix, a hydrogel or a scaffold, for example stiffness. Give the value, the unit and the measurement method of each one. FDA C.9 (D56) | text |
| `fabrication_method` | no | How a matrix, a hydrogel or a scaffold is made. FDA C.9 (D56) | text |
| `material_architecture` | no | The structure of a matrix, a hydrogel or a scaffold, for example pore size or fiber alignment. FDA C.9 (D56) | text |
| `biochemical_properties` | no | The biochemical properties of a matrix, a hydrogel or a scaffold, for example its adhesion ligands. FDA C.9 (D56) | text |
| `biocompatibility_assessment` | no | How the biocompatibility of the material was assessed, and the result. `Device` (M4) uses the same slot. FDA C.9 (D56) | text |
| `substrate_compatibility` | no | The compatibility of the material with the substrate that it is on. FDA C.9 (D56) | text |
| `vendor`, `catalog_number` | no | FDA C.8; schema.org `manufacturer` (close) and `productID`. FUSION `ReagentFacts.catalog_number` | text |
| `lot_number` | no | `IAO:0000132` (lot number). FUSION `ReagentFacts.lot` | text |
| `rrid` | no | Research Resource Identifier, where one exists (mostly antibodies) | pattern `^RRID:\S+$` |

`material_type` values: culture medium (`OBI:0000079`), medium supplement
(for example serum), growth factor or cytokine, extracellular matrix,
hydrogel (`ENVO:01001562`), scaffold, coating, dissociation reagent,
antibody, assay reagent or kit, other. Examine each term in OLS. Record a
value with no term as NAMHub-minted.

Rules:

- **Placement.** README section 2 says which record names a material, and when a
  substrate is on `Device`. There is no separate substrate record (D44).
- **Material or test article.** A substance that is the same for all the
  biospecimens of an experiment is a `Material`. A substance that the
  experiment varies or tests is an `Exposure`, with an optional
  `TestArticle` (M8). For example, TGFB3 is a `Material` when it is a
  standard part of the medium, and an `Exposure` when the biospecimens
  differ in it.
- **Cells.** Cells are not materials. They are `Model` or Biospecimen rows
  (M4, M6).
- **Lots.** One row is one product. When a study reports the lot, make one
  row for each product and lot. ENCODE records antibodies in the same way
  (one `antibody_lot` record for each source, product and lot). The
  biospecimen names the row of the lot that it used (D50). The rows of one
  product have the same `vendor` and `catalog_number`.
- **Amounts.** The concentration of a material in a protocol belongs to the
  protocol (`parameters_description`, or the text slots of
  `CultureProtocol`).

**Reason:** FDA C.8 asks for the culture medium, supplements and culture
surface. Free text cannot show that two studies used the same product, and
it does not hold the vendor, catalog number or lot. Matrices and sera differ
between lots, so these values are necessary to reproduce a model. FDA C.9 lists
the critical characteristics of scaffolds and matrices. Each one has a slot. One
material can have several mechanical properties, measured in different ways, so
the slot is text.

### PR 2: `Protocol` (new; global `protocol_id`)

| Slot | Source and anchor (candidate) | Range |
|---|---|---|
| `protocol_id` | Key. Global, because studies share protocols (D11). | string |
| `protocol_name` (required) | ISA Protocol `name` | text |
| `protocol_type` (required) | ISA Protocol `protocolType`; OBI planned-process terms; C2M2 `biosample.sample_prep_method` for the sample-preparation values | enum: cell culture, differentiation, dissociation, nuclei isolation, sectioning, nucleic acid extraction, library preparation, sequencing, treatment, data transformation (`OBI:0200000`), other |
| `protocol_version` | ISA Protocol `version` | text |
| `protocol_link` | ISA Protocol `uri`. A protocols.io page, a DOI, a code repository, a notebook or another URL. M10 removes this slot from `Sequencing`. | uri |
| `description` | Reuse the shared slot | text |
| `parameters_description` | Free text. The typed fields of `CultureProtocol` (M4) and `ComputationalProtocol` (M10) hold the key parameters. ISA Protocol parameters; FDA C.1 (test-method detail) | text |
| `material_id` | The materials that the protocol uses (PR 1). Blank for a computational protocol. FUSION Process `reagents` (close) | link → Material, multivalued |
| `previous_version_protocol_id` | `prov:wasRevisionOf` | `protocol_id` |

Make a new row for each new version of a protocol. Rows that used the old
version keep their link to it.

Give each `protocol_type` value an OBI `meaning` after the OLS check. Record
a value with no term as NAMHub-minted.

### PR 2: `SupportingFile`

Add `protocol_id` (optional). It links an SOP document
(`supporting_file_type` = protocol) to its `Protocol` record. The document
names the protocol. The protocol does not list its documents (one
direction, README section 2).

**Reason:** One protocol serves many models, biospecimens, exposures and
files. A record stores its type, version and parameters once, and a correction
is made once (D27). Before this module, the only protocol data was a URL that
repeats on every sequencing file.

### FUSION mapping (D33)

README section 1 gives the class mappings. One `Protocol` row is one version.
Slot mappings to the pinned FUSION version:

- `protocol_version` maps to `version_label`.
- `protocol_link` maps to `protocol_uri`.
- `protocol_type` maps to Protocol `protocol_type`.
- `Material.catalog_number` and `.lot_number` map to `ReagentFacts`
  `catalog_number` and `lot`.

## Checks

- The checks in README section 2.
- PR 1: the Curator diff shows only the new `Material` template.
- PR 2: the Curator diff shows only the new `Protocol` template and the
  optional `protocol_id` column on `SupportingFile`.

## Assumptions

1. Submitters fill the `Material` rows first, then the `Protocol` rows, then
   the rows that name them.
2. Computational processing is a `Protocol` too: a `ComputationalProtocol`
   row (M10) with `protocol_type` data transformation. ISA models data
   processing as a process that runs a protocol.

## Open questions

None.
