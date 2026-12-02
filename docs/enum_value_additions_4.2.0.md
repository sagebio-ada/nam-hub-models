# Valid value additions for NAM Hub 4.2.0

**Date:** 2026-12-02

Values added to six enums. Every term was looked up in OLS (or the ROR API for
NCI) on 2026-12-02; all are current and their labels agree. Terms follow
[`pr18_enum_terms.md`](pr18_enum_terms.md): an exact term goes in `meaning`,
a wider one in `broad_mappings`, and a value with no term gets none.

## Summary

| Enum | Before | After | Source |
|---|---|---|---|
| `TissueEnum` | 20 | 120 | MC2 tissue list (`all_valid_values.csv`); terms checked in OLS |
| `CellTypeEnum` | 5 | 29 | Cell types named in the TDCs' v3 Landscape descriptions, plus common MPS components; Cell Ontology terms |
| `SequencingPlatformEnum` | 7 | 31 | MC2 `seqPlatform`, current instruments only, plus PacBio Revio and Element Aviti; EFO terms |
| `ReadIndicatorEnum` | 5 | 6 | MC2 `readIndicator`; for files that hold both reads, such as SRA run files |
| `FunderEnum` | 2 | 3 | Studies table (syn75404711): OPTIMA is NCI-funded |
| `DiseaseFocusEnum` | 14 | 15 | Studies table (syn75404711): OPTIMA's disease focus |

## Left out

- **MC2 tissues:** cell types (Cancer-Associated Fibroblast, Peripheral Blood Mononuclear Cell), placeholders (Not Applicable, Pending Annotation, Unspecified), Prostate (same as Prostate Gland), Lymph (MC2 maps it to lymph node), and Caecum and Cartilage (already here as cecum and cartilage tissue).
- **MC2's UBERON crosswalk** (`kg-pipeline/mappings/crosswalks/tissue_ncit_to_uberon.sssom.tsv`) is lexical and marked unreviewed. Its term was kept only where an exact OLS label or synonym search agreed; otherwise the OLS match was used. The Tissue table notes each replaced term.
- **Sequencing platforms:** discontinued instruments (454, SOLiD, capillary), microarrays, and "Illumina NovaSeq" without a model.
- **Cell types:** annulus fibrosus cell (no CL term) and lymphoblastoid lines (a `CellLine`, not a cell type).

## `TissueEnum`

| Value | Term | Note |
|---|---|---|
| abdominal lymph node | `UBERON:0002507` | MC2 "Intra-Abdominal Lymph Nodes". MC2 has no UBERON term; chosen in OLS. |
| adipose tissue | `UBERON:0001013` | MC2 term confirmed. |
| adrenal gland | `UBERON:0002369` | MC2 term confirmed. |
| alveolus | `UBERON:0003215` | MC2 term confirmed. |
| aorta | `UBERON:0000947` | MC2 term confirmed. |
| artery | `UBERON:0001637` | MC2 term confirmed. |
| axillary lymph node | `UBERON:0001097` | MC2 "Lymph Nodes of Axilla or Arm". MC2 has no UBERON term; chosen in OLS. |
| bile duct | `UBERON:0002394` | MC2 term confirmed. |
| blood | `UBERON:0000178` | MC2 term confirmed. |
| blood vessel | `UBERON:0001981` | MC2 term confirmed. |
| bone | `UBERON:0001474` | Replaces MC2 crosswalk term `UBERON:0004251` (hindlimb zeugopod bone). |
| bone marrow | `UBERON:0002371` | MC2 term confirmed. |
| brain | `UBERON:0000955` | MC2 term confirmed. |
| breast | `UBERON:0000310` | MC2 term confirmed. |
| cardia of stomach | `UBERON:0001162` | MC2 "Cardia". Replaces MC2 crosswalk term `UBERON:0004996` (mucosa of cardia of stomach). |
| cervix uteri | `UBERON:0000002` | MC2 term confirmed. |
| choroid | `UBERON:0001776` | Replaces MC2 crosswalk term `UBERON:0002443` (choroidal blood vessel). |
| connective and soft tissue | `NCIT:C12964` | Replaces MC2 crosswalk term `UBERON:0001734` (palatine uvula). |
| cornea | `UBERON:0000964` | MC2 term confirmed. |
| ear | `UBERON:0001690` | MC2 term confirmed. |
| embryo | `UBERON:0000922` | MC2 term confirmed. |
| embryonic heart | `NCIT:C34153` | Replaces MC2 crosswalk term `UBERON:0006283` (future cardiac ventricle). |
| endocervix | `UBERON:0000458` | MC2 term confirmed. |
| endometrium | `UBERON:0001295` | MC2 term confirmed. |
| endothelium | `UBERON:0001986` | MC2 term confirmed. |
| epithelium | `UBERON:0000483` | MC2 term confirmed. |
| esophagus | `UBERON:0001043` | MC2 term confirmed. |
| eye | `UBERON:0000970` | MC2 term confirmed. |
| fallopian tube | `UBERON:0003889` | MC2 term confirmed. |
| foreskin | `UBERON:0001332` | Replaces MC2 crosswalk term `UBERON:0004812` (male prepuce epithelium). |
| frontal lobe | `UBERON:0016525` | MC2 term confirmed. |
| gastroesophageal junction | `UBERON:0004550` | MC2 term confirmed. |
| gastrointestinal tract | `UBERON:0005409` | Replaces MC2 crosswalk term `UBERON:0011565` (lumen of gastrointestinal system). |
| genitourinary system | `UBERON:0004122` | MC2 "Genitourinary". Replaces MC2 crosswalk term `UBERON:0004122` (genitourinary system). |
| gonad | `UBERON:0000991` | MC2 term confirmed. |
| hair follicle | `UBERON:0002073` | MC2 term confirmed. |
| head and neck | `UBERON:0007811` | Replaces MC2 crosswalk term `UBERON:0002046` (thyroid gland). |
| heart | `UBERON:0000948` | MC2 term confirmed. |
| heart muscle | `UBERON:0002349` | Replaces MC2 crosswalk term `UBERON:0003452` (trabecula carnea cardiac muscle tissue). |
| hematopoietic system | `UBERON:0002390` | MC2 term confirmed. |
| hippocampus | `UBERON:0001954` | Replaces MC2 crosswalk term `UBERON:0003881` (CA1 field of hippocampus). |
| inguinal lymph node | `UBERON:0001542` | MC2 "Lymph Nodes of Inguinal Region or Leg". MC2 has no UBERON term; chosen in OLS. |
| intestine | `UBERON:0000160` | MC2 term confirmed. |
| joint | `UBERON:0000982` | Replaces MC2 crosswalk term `UBERON:0003839` (forelimb joint). |
| kidney | `UBERON:0002113` | MC2 term confirmed. |
| larynx | `UBERON:0001737` | MC2 term confirmed. |
| ligament | `UBERON:0000211` | MC2 term confirmed. |
| liver | `UBERON:0002107` | MC2 term confirmed. |
| lung | `UBERON:0002048` | MC2 term confirmed. |
| lymph node | `UBERON:0000029` | MC2 term confirmed. |
| lymphatic system | `UBERON:0002465` | MC2 term confirmed. |
| lymphoid tissue | `UBERON:0001744` | MC2 term confirmed. |
| main bronchus | `UBERON:0002182` | MC2 term confirmed. |
| mammary gland | `UBERON:0001911` | MC2 term confirmed. |
| meninges | `UBERON:0010743` | Replaces MC2 crosswalk term `UBERON:0003290` (meninx of diencephalon). |
| mesenchyme | `UBERON:0003104` | MC2 term confirmed. |
| mucosa | `UBERON:0000344` | MC2 term confirmed. |
| muscle tissue | `UBERON:0002385` | MC2 "Muscle". Replaces MC2 crosswalk term `UBERON:0004229` (urinary bladder trigone smooth muscle). |
| nasal cavity | `UBERON:0001707` | MC2 term confirmed. |
| nervous system | `UBERON:0001016` | Replaces MC2 crosswalk term `UBERON:0000007` (pituitary gland). |
| olfactory mucosa | `UBERON:0005386` | MC2 term confirmed. |
| omentum | `UBERON:0003688` | MC2 term confirmed. |
| oral cavity | `UBERON:0000167` | MC2 term confirmed. |
| oral mucosa | `UBERON:0003729` | Replaces MC2 crosswalk term `UBERON:0003343` (mucosa of oral region). |
| ovary | `UBERON:0000992` | MC2 term confirmed. |
| pancreas | `UBERON:0001264` | MC2 term confirmed. |
| pelvic lymph node | `UBERON:0015876` | MC2 "Pelvic Lymph Nodes". Replaces MC2 crosswalk term `UBERON:0015876` (pelvic lymph node). |
| periodontal ligament | `UBERON:0008266` | MC2 has no UBERON term; chosen in OLS. |
| peripheral nervous system | `UBERON:0000010` | MC2 "Peripheral Nerves". Replaces MC2 crosswalk term `UBERON:0002410` (autonomic nervous system). |
| peritoneum | `UBERON:0002358` | MC2 term confirmed. |
| pharynx | `UBERON:0006562` | MC2 term confirmed. |
| pituitary gland | `UBERON:0000007` | MC2 term confirmed. |
| placenta | `UBERON:0001987` | MC2 term confirmed. |
| pleura | `UBERON:0000977` | MC2 has no UBERON term; chosen in OLS. |
| prostate gland | `UBERON:0002367` | MC2 term confirmed. |
| reproductive system | `UBERON:0000990` | MC2 term confirmed. |
| respiratory system | `UBERON:0001004` | MC2 term confirmed. |
| salivary gland | `UBERON:0001044` | Replaces MC2 crosswalk term `UBERON:0004809` (salivary gland epithelium). |
| sclera | `UBERON:0001773` | MC2 term confirmed. |
| sinonasal tract | `NCIT:C54292` | MC2 has no UBERON term; chosen in OLS. |
| skin | `UBERON:0000014` | Replaces MC2 crosswalk term `UBERON:0003530` (pedal digit skin). |
| small intestine | `UBERON:0002108` | MC2 term confirmed. |
| spinal cord | `UBERON:0002240` | MC2 term confirmed. |
| spleen | `UBERON:0002106` | MC2 term confirmed. |
| synovial membrane | `UBERON:0002018` | MC2 term confirmed. |
| tendon | `UBERON:0000043` | MC2 term confirmed. |
| testis | `UBERON:0000473` | MC2 term confirmed. |
| thoracic lymph node | `UBERON:0007644` | MC2 "Intrathoracic Lymph Nodes". MC2 has no UBERON term; chosen in OLS. |
| thymus | `UBERON:0002370` | MC2 term confirmed. |
| thyroid gland | `UBERON:0002046` | MC2 term confirmed. |
| tongue | `UBERON:0001723` | MC2 term confirmed. |
| tonsil | `UBERON:0002372` | MC2 term confirmed. |
| trachea | `UBERON:0003126` | MC2 term confirmed. |
| umbilical cord | `UBERON:0002331` | MC2 term confirmed. |
| urinary bladder | `UBERON:0001255` | MC2 "Bladder". Replaces MC2 crosswalk term `UBERON:0004230` (urinary bladder neck smooth muscle). |
| uterus | `UBERON:0000995` | MC2 term confirmed. |
| vagina | `UBERON:0000996` | MC2 term confirmed. |
| vascular endothelium | `UBERON:0004638` | Replaces MC2 crosswalk term `UBERON:0013694` (brain endothelium). |
| vein | `UBERON:0001638` | MC2 term confirmed. |
| vertebra | `UBERON:0002412` | MC2 term confirmed. |

## `CellTypeEnum`

| Value | Term |
|---|---|
| induced pluripotent stem cell | `EFO:0004905` |
| mesenchymal stem cell | `CL:0000134` |
| fibroblast | `CL:0000057` |
| synovial fibroblast | `CL:0002301` |
| tendon cell | `CL:0000388` |
| nucleus pulposus cell | `CL:0002564` |
| cell of skeletal muscle | `CL:0000188` |
| cardiac muscle cell | `CL:0000746` |
| hepatocyte | `CL:0000182` |
| hepatic stellate cell | `CL:0000632` |
| epithelial cell | `CL:0000066` |
| intestinal epithelial cell | `CL:0002563` |
| epithelial cell of proximal tubule | `CL:0002306` |
| pancreatic acinar cell | `CL:0002064` |
| stromal cell of endometrium | `CL:0002255` |
| endothelial cell | `CL:0000115` |
| neuron | `CL:0000540` |
| nociceptive neuron | broad: `CL:0000540` |
| astrocyte | `CL:0000127` |
| leukocyte | `CL:0000738` |
| macrophage | `CL:0000235` |
| monocyte | `CL:0000576` |
| T cell | `CL:0000084` |
| B cell | `CL:0000236` |

## `SequencingPlatformEnum`

| Value | Term |
|---|---|
| Illumina MiSeq | `EFO:0004205` |
| Illumina MiniSeq | `EFO:0008636` |
| Illumina iSeq 100 | `EFO:0008635` |
| Illumina NextSeq 550 | `EFO:0008566` |
| Illumina NextSeq 1000 | `EFO:0010962` |
| Illumina HiSeq 2000 | `EFO:0004203` |
| Illumina HiSeq 2500 | `EFO:0008565` |
| Illumina HiSeq 3000 | `EFO:0008564` |
| Illumina HiSeq X | `EFO:0008567` |
| MGI DNBSEQ-T7 | `EFO:0920057` |
| MGI DNBSEQ-G400 | — |
| BGI MGISEQ-2000 | `EFO:0700018` |
| BGISEQ-500 | — |
| Ion Torrent S5 | — |
| Ion Torrent Proton | — |
| PacBio Sequel system | `EFO:0008630` |
| PacBio Sequel II system | `EFO:0700015` |
| PacBio RS II | `EFO:0008631` |
| PacBio Revio | `EFO:0920006` |
| ONT MinION | `EFO:0008632` |
| ONT GridION X5 | `EFO:0008633` |
| ONT PromethION | `EFO:0008634` |
| Ultima UG100 | `EFO:0920005` |
| Element Aviti | `EFO:0920008` |

## `ReadIndicatorEnum`

| Value | Term |
|---|---|
| R1&R2 | — |

## `FunderEnum`

| Value | Term |
|---|---|
| NCI | `ror:040gcmg81` |

## `DiseaseFocusEnum`

| Value | Term |
|---|---|
| Colorectal cancer | `MONDO:0005575` |
