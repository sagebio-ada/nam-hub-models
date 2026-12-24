# Diagnosis values for all TDCs

**Date:** 2026-12-17

`DiagnosisEnum` had only IBD values (Crohn's disease, Ulcerative colitis,
IBD-unclassified), plus Healthy control and Not reported. Every TDC project
now has a Diagnosis RecordSet bound to `NAMhub-Diagnosis`, so the TDCs other
than CCHMC could not record their individuals' diagnoses. This change adds 15
values, taken from the diseases named in the TDCs' v3 Data Landscapes
(`DatasetDescription`, `ContextOfUse`, `StudyAim`).

## How the terms were found

Each term was looked up in OLS (MONDO) on 2026-12-17. All terms are current,
and each one is an exact match, so it goes in `meaning`
(see [pr18_enum_terms.md](pr18_enum_terms.md), section 1).

## Added values

| TDC | Value | Term | OLS label | Landscape source |
|---|---|---|---|---|
| BWH | Rheumatoid arthritis | MONDO:0008383 | rheumatoid arthritis | Study aim: in vitro and in silico NAMs for rheumatoid arthritis drug discovery |
| BWH | Achondroplasia | MONDO:0007037 | achondroplasia | Achondroplasia organoids for disease phenotypes |
| BWH | Progressive pseudorheumatoid arthropathy of childhood | MONDO:0008827 | progressive pseudorheumatoid arthropathy of childhood | PPAC organoids for disease phenotypes |
| CCHMC | MASLD | MONDO:0013209 | metabolic dysfunction-associated steatotic liver disease | Organoid lines from MASLD donors |
| CCHMC | MASH | MONDO:0007027 | metabolic dysfunction-associated steatohepatitis | Organoid lines from MASH donors, with and without fibrosis |
| CCHMC | Acute recurrent pancreatitis | MONDO:0018989 | recurrent acute pancreatitis | Pancreatitis datasets (acute recurrent and chronic) |
| CCHMC | Chronic pancreatitis | MONDO:0005003 | chronic pancreatitis | Pancreatitis datasets (acute recurrent and chronic) |
| MIT | Endometriosis | MONDO:0005133 | endometriosis | Study aim: model endometriosis and adenomyosis |
| MIT | Adenomyosis | MONDO:0010888 | adenomyosis | Study aim: model endometriosis and adenomyosis |
| MIT | Polycystic ovary syndrome | MONDO:0008487 | polycystic ovary syndrome | Patient cell banks for PCOS |
| JHU | Alzheimer's disease | MONDO:0004975 | Alzheimer disease | Alzheimer's disease organoid models |
| JHU | SYNGAP1-related intellectual disability | MONDO:0012960 | intellectual developmental disorder, autosomal dominant 5 | SYNGAP1-ID organoid models. The MONDO term's synonyms include "SYNGAP1-related non-syndromic intellectual disability" |
| NCATS | Systemic sclerosis | MONDO:0005100 | systemic sclerosis | Scleroderma patient-derived skin microtissues |
| NCATS | Hermansky-Pudlak syndrome with pulmonary fibrosis | MONDO:0016501 | Hermansky-Pudlak syndrome with pulmonary fibrosis | Patient-derived HPSPF lung microtissues |
| NCATS | Preeclampsia | MONDO:0005081 | preeclampsia | Placenta tissue models of fibrosis for preeclampsia |

The value titles follow the existing ones: sentence case, with the common
abbreviation (MASLD, MASH) where the Landscapes use it. The description gives
the full name or other names where they help.

## Not added

- **Stanford:** the Landscape names only "cardiovascular disease", which is
  a research area, not a diagnosis. Specific values wait for Stanford to say
  which conditions its patient lines have.
- **TAMU:** the Landscape names no disease. Its data is toxicology on
  population-based cells.
- **Substance-induced liver fibrosis (NCATS):** a pilot that induces
  fibrosis in microtissues, not a diagnosis of an individual.
- **Acute pancreatitis (single episode):** the CCHMC Landscape names only
  acute recurrent and chronic pancreatitis.
