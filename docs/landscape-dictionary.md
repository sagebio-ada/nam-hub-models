# Data Landscape dictionary

Every field of the Data Landscape, and the values each one accepts. For how to fill the landscape in, see [How to Complete Data Landscape](https://help.namhub.org/help/how-to-complete-data-landscape).

Generated from the NAMHub schema, version 4.1.0. Edit the schema rather than this page.

## Fields

| Field | Required | Values | Description |
| --- | --- | --- | --- |
| **Landscape ID** | Yes | Free text | Unique identifier for the landscape entry. |
| **Dataset Name** | Yes | Free text | Name of the dataset. |
| **Dataset Group** |  | Free text | Identifier shared by every row that describes the same dataset, where the dataset is split into one row per file type. Also set one on a single-row dataset when another dataset's Derived From names it. |
| **Derived From** |  | Free text | Optional. Dataset Group of the dataset this row's files are processed from, such as the FASTQ dataset a count matrix was produced from. |
| **Dataset Description** | Yes | Free text | A text description of the files contained in this dataset. |
| **Dataset Assay** | Yes | [206 values](#dataset-assay) | Experimental method used to generate files in the dataset. |
| **Dataset Species** | Yes | [13 values](#dataset-species) | Species of origin associated with files in the dataset. |
| **Dataset File Format** | Yes | [129 values](#dataset-file-format) | File type of the files this row describes. Each row covers one file type; a dataset with several file types has one row for each, sharing a Dataset Group. List only the file types required to process this data type independently. |
| **Dataset Category** | Yes | [60 values](#dataset-category) | Type of data or scientific content represented in the dataset (e.g. gene expression, imaging, clinical data) — see valid values for the full list. |
| **Dataset Processing Level** | Yes | [7 values](#dataset-processing-level) | Level of processing associated with the dataset. Always list the raw (Level 1) data; list processed levels only where agreed with the NAMHub data team. |
| **Context Of Use** | Yes | Free text, several permitted | Free-text statement of the intended context(s) of use for this dataset — how and for what purpose the data is meant to be used, following the FDA Biomarker Qualification Program's Context of Use framework (https://www.fda.gov/drugs/biomarker-qualification-program/context-use). Multiple values permitted. |
| **Applicable Standards** |  | Free text | Optional. Controlled vocabularies, ontologies or data models your team already uses to organize and annotate these files. Used to inform the NAMHub metadata model. |
| **Expected Number Of Samples** | Yes | integer | Estimated total number of physical biospecimen samples represented in the dataset (e.g. 200 participants at 3 time points = 600 total samples). Used with File Ratio to work out how many files to expect, and to track completeness: an estimate is fine, and a difference from what is eventually uploaded is something to discuss, not a penalty. |
| **File Ratio** | Yes | integer | Number of files of this row's file type, relative to its samples and read according to File Ratio Unit. For example: 2 Files per sample for paired-end FASTQs, 30 Samples per file for a count matrix covering 30 samples, or 1 Total files for a Docker image. |
| **File Ratio Unit** | Yes | [3 values](#file-ratio-unit) | How to read File Ratio: as files per sample, as samples per file, or as a total count for data that isn't organized by sample. |
| **Upload By Date** | Yes | Free text | Deadline by which files for this dataset must be uploaded, within the project period. Uploading earlier is welcome. Dates are expected to shift; plan uploads in regular, small batches that roughly follow when the data is generated. |
| **Data Contribution Lead** | Yes | Free text | Name of the one person responsible for uploading and curating this dataset's files and metadata, usually a computational biologist or data manager. They will be assigned the curation task. Name a single person, and do not list the principal investigator. |
| **Study Name** | Yes | Free text | Full display name of the study. |
| **Study Aim** | Yes | Free text | Key connecting the expected data to aims in the research proposal. |
| **Comments** |  | Free text | Additional information not captured in other fields. |

## Fields with a fixed list of values

### Dataset Assay

`dataset_assay` · 206 values

Experimental method used to generate files in the dataset.

<details>
<summary>206 values — click to expand</summary>

| Value | Schema key |
| --- | --- |
| ATAC-seq | `atac_seq` |
| CAPP-seq | `capp_seq` |
| CUT&RUN | `cut_run` |
| ChIP-seq | `chip_seq` |
| ERR bisulfite sequencing | `err_bisulfite_sequencing` |
| HI-C | `hi_c` |
| ISO-seq | `iso_seq` |
| NOMe-seq | `nome_seq` |
| RNA array | `rna_array` |
| RNA-seq | `rna_seq` |
| SNP array | `snp_array` |
| SaferSeqS | `safer_seqs` |
| Sanger sequencing | `sanger_sequencing` |
| T cell receptor repertoire sequencing | `t_cell_receptor_repertoire_sequencing` |
| bisulfite sequencing | `bisulfite_sequencing` |
| jumping library | `jumping_library` |
| lncRNA-seq | `lncrna_seq` |
| methylation array | `methylation_array` |
| miRNA array | `mirna_array` |
| miRNA-seq | `mirna_seq` |
| next-generation sequencing | `next_generation_sequencing` |
| next generation targeted sequencing | `next_generation_targeted_sequencing` |
| oxBS-seq | `oxbs_seq` |
| ribo-seq | `ribo_seq` |
| scCGI-seq | `sccgi_seq` |
| single cell ATAC-seq | `single_cell_atac_seq` |
| single-cell RNA-seq | `single_cell_rna_seq` |
| single-nucleus RNA-seq | `single_nucleus_rna_seq` |
| single-nucleus ATAC-seq | `single_nucleus_atac_seq` |
| spatial transcriptomics | `spatial_transcriptomics` |
| targeted exome sequencing | `targeted_exome_sequencing` |
| whole exome sequencing | `whole_exome_sequencing` |
| whole genome sequencing | `whole_genome_sequencing` |
| 3D confocal imaging | `three_d_confocal_imaging` |
| 3D electron microscopy | `three_d_electron_microscopy` |
| 3D imaging | `three_d_imaging` |
| CODEX | `codex` |
| DNA optical mapping | `dna_optical_mapping` |
| Fluorescence In Situ Hybridization | `fluorescence_in_situ_hybridization` |
| Magnetization-Prepared Rapid Gradient Echo MRI | `magnetization_prepared_rapid_gradient_echo_mri` |
| SUSHI | `sushi` |
| atomic force microscopy | `atomic_force_microscopy` |
| Autoradiography | `autoradiography` |
| brightfield microscopy | `brightfield_microscopy` |
| calcium imaging | `calcium_imaging` |
| live imaging | `live_imaging` |
| Histology | `histology` |
| confocal microscopy | `confocal_microscopy` |
| electron microscopy | `electron_microscopy` |
| conventional MRI | `conventional_mri` |
| diffusion MRI | `diffusion_mri` |
| fluorescence microscopy assay | `fluorescence_microscopy_assay` |
| functional MRI | `functional_mri` |
| gel filtration chromatography | `gel_filtration_chromatography` |
| high content screen | `high_content_screen` |
| high frequency ultrasound | `high_frequency_ultrasound` |
| Immunocytochemistry | `immunocytochemistry` |
| Immunofluorescence | `immunofluorescence` |
| Immunohistochemistry | `immunohistochemistry` |
| in vivo bioluminescence | `in_vivo_bioluminescence` |
| laser speckle imaging | `laser_speckle_imaging` |
| magnetic resonance angiography | `magnetic_resonance_angiography` |
| magnetic resonance spectroscopy | `magnetic_resonance_spectroscopy` |
| optical coherence tomography | `optical_coherence_tomography` |
| optical tomography | `optical_tomography` |
| phase-contrast microscopy | `phase_contrast_microscopy` |
| second harmonic generation imaging | `second_harmonic_generation_imaging` |
| Photograph | `photograph` |
| positron emission tomography | `positron_emission_tomography` |
| spatial frequency domain imaging | `spatial_frequency_domain_imaging` |
| traction force microscopy | `traction_force_microscopy` |
| transcranial doppler ultrasonography | `transcranial_doppler_ultrasonography` |
| western blot | `western_blot` |
| FIA-MSMS | `fia_msms` |
| FTIR spectroscopy | `ftir_spectroscopy` |
| MIB/MS | `mib_ms` |
| MudPIT | `mudpit` |
| RPPA | `rppa` |
| TMT quantitation | `tmt_quantitation` |
| high-performance liquid chromatography/tandem mass spectrometry | `high_performance_liquid_chromatography_tandem_mass_spectrometry` |
| label free mass spectrometry | `label_free_mass_spectrometry` |
| liquid chromatography-electrochemical detection | `liquid_chromatography_electrochemical_detection` |
| liquid chromatography/mass spectrometry | `liquid_chromatography_mass_spectrometry` |
| liquid chromatography/tandem mass spectrometry | `liquid_chromatography_tandem_mass_spectrometry` |
| mass spectrometry | `mass_spectrometry` |
| proximity extension assay | `proximity_extension_assay` |
| SomaScan | `soma_scan` |
| ultra high-performance liquid chromatography/tandem mass spectrometry | `ultra_high_performance_liquid_chromatography_tandem_mass_spectrometry` |
| AlgometRx Nociometer | `algomet_rx_nociometer` |
| quantitative sensory testing | `quantitative_sensory_testing` |
| Child Behavior Checklist for Ages 1.5-5 | `child_behavior_checklist_for_ages_1_5_5` |
| Child Behavior Checklist for Ages 6-18 | `child_behavior_checklist_for_ages_6_18` |
| Children's Dermatology Life Quality Index Questionnaire | `children_s_dermatology_life_quality_index_questionnaire` |
| Corsi blocks | `corsi_blocks` |
| FACE-Q Appearance-related Distress | `face_q_appearance_related_distress` |
| Focus group | `focus_group` |
| Interview | `interview` |
| NIH Toolbox | `nih_toolbox` |
| PROMIS Cognitive Function | `promis_cognitive_function` |
| Riccardi and Ablon scales | `riccardi_and_ablon_scales` |
| Skindex-16 | `skindex_16` |
| Social Responsiveness Scale | `social_responsiveness_scale` |
| Social Responsiveness Scale Second Edition | `social_responsiveness_scale_second_edition` |
| Von Frey test | `von_frey_test` |
| Actigraphy | `actigraphy` |
| active avoidance learning behavior assay | `active_avoidance_learning_behavior_assay` |
| auditory brainstem response | `auditory_brainstem_response` |
| blood chemistry measurement | `blood_chemistry_measurement` |
| body size trait measurement | `body_size_trait_measurement` |
| cNF-Skindex | `cnf_skindex` |
| clinical data | `clinical_data` |
| cognitive assessment | `cognitive_assessment` |
| contextual conditioning behavior assay | `contextual_conditioning_behavior_assay` |
| distortion product otoacoustic emissions | `distortion_product_otoacoustic_emissions` |
| elevated plus maze test | `elevated_plus_maze_test` |
| feeding assay | `feeding_assay` |
| gait measurement | `gait_measurement` |
| Genotyping | `genotyping` |
| grip strength | `grip_strength` |
| hand-held dynamometry | `hand_held_dynamometry` |
| metabolic screening | `metabolic_screening` |
| n-back task | `n_back_task` |
| neuropsychological assessment | `neuropsychological_assessment` |
| novelty response behavior assay | `novelty_response_behavior_assay` |
| open field test | `open_field_test` |
| optokinetic reflex assay | `optokinetic_reflex_assay` |
| pattern electroretinogram | `pattern_electroretinogram` |
| Polysomnography | `polysomnography` |
| pure tone average | `pure_tone_average` |
| Questionnaire | `questionnaire` |
| rotarod performance test | `rotarod_performance_test` |
| Scale | `scale` |
| six-minute walk test | `six_minute_walk_test` |
| Weight | `weight` |
| Survival | `survival` |
| word recognition score | `word_recognition_score` |
| 2D AlamarBlue absorbance | `two_d_alamar_blue_absorbance` |
| 2D AlamarBlue fluorescence | `two_d_alamar_blue_fluorescence` |
| 3D microtissue viability | `three_d_microtissue_viability` |
| ATPase activity assay | `atpase_activity_assay` |
| BrdU proliferation assay | `brdu_proliferation_assay` |
| ELISA | `elisa` |
| EdU proliferation assay | `edu_proliferation_assay` |
| FLIPR high-throughput cellular screening | `flipr_high_throughput_cellular_screening` |
| HPLC | `hplc` |
| Luminex | `luminex` |
| Migration Assay | `migration_assay` |
| STR profile | `str_profile` |
| TIDE | `tide` |
| TriKinetics activity monitoring | `tri_kinetics_activity_monitoring` |
| Array | `array` |
| blue native PAGE | `blue_native_page` |
| SDS-PAGE | `sds_page` |
| bone histomorphometry | `bone_histomorphometry` |
| cAMP-Glo Max Assay | `camp_glo_max_assay` |
| calcium retention capacity assay | `calcium_retention_capacity_assay` |
| cell competition | `cell_competition` |
| cell count | `cell_count` |
| cell painting | `cell_painting` |
| cell permeability assay | `cell_permeability_assay` |
| cell proliferation | `cell_proliferation` |
| cell viability assay | `cell_viability_assay` |
| combination library screen | `combination_library_screen` |
| combination screen | `combination_screen` |
| complex II enzyme activity assay | `complex_ii_enzyme_activity_assay` |
| compound screen | `compound_screen` |
| current clamp assay | `current_clamp_assay` |
| differential scanning calorimetry | `differential_scanning_calorimetry` |
| dynamic light scattering | `dynamic_light_scattering` |
| Electrochemiluminescence | `electrochemiluminescence` |
| electrophoretic light scattering | `electrophoretic_light_scattering` |
| flow cytometry | `flow_cytometry` |
| focus forming assay | `focus_forming_assay` |
| gel permeation chromatography | `gel_permeation_chromatography` |
| Immunoassay | `immunoassay` |
| in silico synthesis | `in_silico_synthesis` |
| in vitro tumorigenesis | `in_vitro_tumorigenesis` |
| in vivo PDX viability | `in_vivo_pdx_viability` |
| in vivo tumor growth | `in_vivo_tumor_growth` |
| light scattering assay | `light_scattering_assay` |
| local field potential recording | `local_field_potential_recording` |
| long term potentiation assay | `long_term_potentiation_assay` |
| massively parallel reporter assay | `massively_parallel_reporter_assay` |
| Microrheology | `microrheology` |
| multi-electrode array | `multi_electrode_array` |
| nanoparticle tracking analysis | `nanoparticle_tracking_analysis` |
| oscillatory rheology | `oscillatory_rheology` |
| oxygen consumption assay | `oxygen_consumption_assay` |
| perineurial cell thickness | `perineurial_cell_thickness` |
| pharmacokinetic ADME assay | `pharmacokinetic_adme_assay` |
| polymerase chain reaction | `polymerase_chain_reaction` |
| quantitative PCR | `quantitative_pcr` |
| reactive oxygen species assay | `reactive_oxygen_species_assay` |
| reporter gene assay | `reporter_gene_assay` |
| split-GFP assay | `split_gfp_assay` |
| Rheometry | `rheometry` |
| sandwich ELISA | `sandwich_elisa` |
| single molecule drug screen assay | `single_molecule_drug_screen_assay` |
| small molecule library screen | `small_molecule_library_screen` |
| sorbitol dehydrogenase activity level assay | `sorbitol_dehydrogenase_activity_level_assay` |
| static histomorphometry | `static_histomorphometry` |
| static light scattering | `static_light_scattering` |
| trans-endothelial electrical resistance | `trans_endothelial_electrical_resistance` |
| twin spot assay | `twin_spot_assay` |
| whole-cell patch clamp | `whole_cell_patch_clamp` |
| Unknown | `unknown` |

</details>

### Dataset Species

`dataset_species` · 13 values

Species of origin associated with files in the dataset.

| Value | Schema key |
| --- | --- |
| Danio rerio | `danio_rerio` |
| Drosophila melanogaster | `drosophila_melanogaster` |
| Gallus gallus | `gallus_gallus` |
| Homo sapiens | `homo_sapiens` |
| Mus musculus | `mus_musculus` |
| Macaca nemestrina | `macaca_nemestrina` |
| Mus musculus (humanized) | `mus_musculus_humanized` |
| Oryctolagus cuniculus | `oryctolagus_cuniculus` |
| Pan troglodytes | `pan_troglodytes` |
| Rattus norvegicus | `rattus_norvegicus` |
| Rhesus macaque | `rhesus_macaque` |
| Sus scrofa | `sus_scrofa` |
| Unknown | `unknown` |

### Dataset File Format

`dataset_file_format` · 129 values

File type of the files this row describes. Each row covers one file type; a dataset with several file types has one row for each, sharing a Dataset Group. List only the file types required to process this data type independently.

<details>
<summary>129 values — click to expand</summary>

| Value | Schema key |
| --- | --- |
| Bai | `bai` |
| Bam | `bam` |
| Bcf | `bcf` |
| Bed | `bed` |
| bed broadPeak | `bed_broad_peak` |
| bed gappedPeak | `bed_gapped_peak` |
| bed narrowPeak | `bed_narrow_peak` |
| Bedgraph | `bedgraph` |
| Bgzip | `bgzip` |
| Cloupe | `cloupe` |
| Bigwig | `bigwig` |
| Cnn | `cnn` |
| Cnr | `cnr` |
| Cns | `cns` |
| Crai | `crai` |
| Cram | `cram` |
| Csi | `csi` |
| Ctab | `ctab` |
| Dup | `dup` |
| Fasta | `fasta` |
| Fastq | `fastq` |
| Flagstat | `flagstat` |
| Gct | `gct` |
| Gff3 | `gff3` |
| Gtf | `gtf` |
| Hic | `hic` |
| Maf | `maf` |
| H5ad | `h5ad` |
| Mtx | `mtx` |
| Plink | `plink` |
| Recal | `recal` |
| Sam | `sam` |
| Seg | `seg` |
| Sf | `sf` |
| Sra | `sra` |
| tagAlign | `tag_align` |
| Tbi | `tbi` |
| Tranches | `tranches` |
| Vcf | `vcf` |
| Wiggle | `wiggle` |
| DICOM | `dicom` |
| NWB | `nwb` |
| PAR | `par` |
| REC | `rec` |
| Aci | `aci` |
| Avi | `avi` |
| Bmp | `bmp` |
| Czi | `czi` |
| Dm3 | `dm3` |
| Hdr | `hdr` |
| Img | `img` |
| Jpg | `jpg` |
| Lif | `lif` |
| Mov | `mov` |
| Nii | `nii` |
| ome-tiff | `ome_tiff` |
| Png | `png` |
| Svs | `svs` |
| Sws | `sws` |
| Tif | `tif` |
| Tom | `tom` |
| Sentrix descriptor file | `sentrix_descriptor_file` |
| Bpm | `bpm` |
| Cel | `cel` |
| Chp | `chp` |
| Dat | `dat` |
| Idat | `idat` |
| Locs | `locs` |
| Msf | `msf` |
| mzML | `mzml` |
| .d | `bruker_d` |
| Raw | `raw` |
| Skyline | `skyline` |
| RCC | `rcc` |
| Csv | `csv` |
| Excel | `excel` |
| Parquet | `parquet` |
| Tsv | `tsv` |
| MATLAB script | `matlab_script` |
| Python script | `python_script` |
| R script | `r_script` |
| bash script | `bash_script` |
| Js | `js` |
| Jupyter notebook | `jupyter_notebook` |
| MATLAB data | `matlab_data` |
| RData | `rdata` |
| SDAT | `sdat` |
| SPAR | `spar` |
| Json | `json` |
| Prism | `prism` |
| Rds | `rds` |
| Seurat Object | `seurat_object` |
| Sqlite | `sqlite` |
| Xml | `xml` |
| Yaml | `yaml` |
| 7z | `seven_z` |
| docker image | `docker_image` |
| Gzip | `gzip` |
| Tar | `tar` |
| Zip | `zip` |
| Ai | `ai` |
| Doc | `doc` |
| Html | `html` |
| Hyperlink | `hyperlink` |
| Md | `md` |
| Pdf | `pdf` |
| Powerpoint | `powerpoint` |
| Txt | `txt` |
| MPEG-4 | `mpeg_4` |
| Ab1 | `ab1` |
| Abf | `abf` |
| Dna | `dna` |
| Edat3 | `edat3` |
| Fcs | `fcs` |
| Fig | `fig` |
| Gb | `gb` |
| H5 | `h5` |
| Hdf5 | `hdf5` |
| Idx | `idx` |
| Psydat | `psydat` |
| Pzfx | `pzfx` |
| Rmd | `rmd` |
| Sav | `sav` |
| Sdf | `sdf` |
| Sif | `sif` |
| Svg | `svg` |
| Unknown | `unknown` |
| Ome-zarr | `ome_zarr` |
| Github Repo | `github_repo` |

</details>

### Dataset Category

`dataset_category` · 60 values

Type of data or scientific content represented in the dataset (e.g. gene expression, imaging, clinical data) — see valid values for the full list.

<details>
<summary>60 values — click to expand</summary>

| Value | Schema key |
| --- | --- |
| aligned reads | `aligned_reads` |
| annotated germline variants | `annotated_germline_variants` |
| annotated somatic mutation | `annotated_somatic_mutation` |
| audio transcript | `audio_transcript` |
| behavioral data | `behavioral_data` |
| capsid sequence | `capsid_sequence` |
| cellular physiology | `cellular_physiology` |
| Characteristic | `characteristic` |
| chromatin activity | `chromatin_activity` |
| Clinical | `clinical` |
| copy number variants | `copy_number_variants` |
| count matrix | `count_matrix` |
| data index | `data_index` |
| data sharing plan | `data_sharing_plan` |
| Demographics | `demographics` |
| drug combination screen | `drug_combination_screen` |
| drug screen | `drug_screen` |
| Electrophysiology | `electrophysiology` |
| epidemiological data | `epidemiological_data` |
| gene expression | `gene_expression` |
| gene expression matrix | `gene_expression_matrix` |
| quantified gene expression | `quantified_gene_expression` |
| genomic features | `genomic_features` |
| genomic variants | `genomic_variants` |
| germline variants | `germline_variants` |
| guide RNA sequence | `guide_rna_sequence` |
| Image | `image` |
| Immunoassay | `immunoassay` |
| isoform expression | `isoform_expression` |
| Kinomics | `kinomics` |
| mask image | `mask_image` |
| mass spectrometry data | `mass_spectrometry_data` |
| Metabolomics | `metabolomics` |
| Model | `model` |
| molecular property | `molecular_property` |
| morphology parameter | `morphology_parameter` |
| Network | `network` |
| nucleic acid sequence record | `nucleic_acid_sequence_record` |
| over-representation data | `over_representation_data` |
| particle characterization | `particle_characterization` |
| Pharmacokinetics | `pharmacokinetics` |
| physiology parameter | `physiology_parameter` |
| plasmid sequence | `plasmid_sequence` |
| Plot | `plot` |
| primer sequence | `primer_sequence` |
| probe sequence | `probe_sequence` |
| promoter sequence | `promoter_sequence` |
| protein interaction data | `protein_interaction_data` |
| protein interaction raw data | `protein_interaction_raw_data` |
| Proteomics | `proteomics` |
| raw counts | `raw_counts` |
| reference sequence | `reference_sequence` |
| Report | `report` |
| somatic variants | `somatic_variants` |
| structural variants | `structural_variants` |
| survey data | `survey_data` |
| text data | `text_data` |
| Volume | `volume` |
| Weight | `weight` |
| Unknown | `unknown` |

</details>

### Dataset Processing Level

`dataset_processing_level` · 7 values

Level of processing associated with the dataset. Always list the raw (Level 1) data; list processed levels only where agreed with the NAMHub data team.

| Value | Schema key | Description |
| --- | --- | --- |
| Level 1 | `level_1` | Raw or minimally processed data. |
| Level 2 | `level_2` | Data that has undergone a basic or initial processing step, like quality control, alignment, or stitching. |
| Level 3 | `level_3` | Files that contain summary counts, coverage files, or other processed representations of the data. |
| Level 4 | `level_4` | Files that contain data related to applied models or aggregate representations of the data. |
| Auxiliary | `auxiliary` | Additional files that contain information or experimental details, but do not contain data or processed derivatives. |
| Not Applicable | `not_applicable` | Files that fall outside of the level structure or are uploaded as a package. |
| Metadata | `metadata` | Files that are or will be stored and shared as metadata. |

### File Ratio Unit

`file_ratio_unit` · 3 values

How to read File Ratio: as files per sample, as samples per file, or as a total count for data that isn't organized by sample.

| Value | Schema key | Description |
| --- | --- | --- |
| Files per sample | `files_per_sample` | The File Ratio is the number of files for each sample, such as 2 for paired-end FASTQs. |
| Samples per file | `samples_per_file` | The File Ratio is the number of samples each file holds, for files that combine several samples, such as a count matrix. |
| Total files | `total_files` | The File Ratio is the total number of files, for data that isn't organized by sample, such as a model, code or a protocol. |
