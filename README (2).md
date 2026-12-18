# AgenticAI-Security

Research materials for **A systematic review of how autonomy changes cybersecurity risk in large language model agents and where security enforcement should sit**.

[How to cite](#how-to-cite) · [Authors and affiliations](#authors-and-affiliations) · [Citation metadata](CITATION.cff)

When a language model agent causes a security failure, which decisions did it make autonomously? Would the same failure have occurred under tighter control? This review examines the comparisons needed to answer those questions and where security checks can prevent an unsafe action.

## Evidence base

| Stage | Scope |
| --- | --- |
| Scopus screening | Seven searches returned 1,598 rows. Deduplication yielded 1,224 distinct publications, including 478 classified as primary studies. |
| Detailed coding | The review examined 72 primary studies in depth. Of these, 51 mentioned a comparison in the abstract and 21 were selected to broaden coverage. |
| OpenAlex coverage check | The separate search identified 4,203 additional records. A sample of 300 was used to evaluate the screening filter. |

The 72 studies were deliberately selected. Their results describe the coded sample and cannot establish how common a finding is across the field.

## Guide to the research files

| File | Contents |
| --- | --- |
| `search_and_deduplication_summary.json` | Search counts, duplicate records and publication characteristics |
| `screening_summary.json` | Aggregate screening decisions for the 1,224 Scopus publications |
| `layer_counts.json` | Counts and matching rules for components of agent systems |
| `openalex_flow.json` | OpenAlex retrieval, exclusions, filtering and validation counts |
| `reported_contrasts.json` | Paired values from individual studies. Compare values within each study. |
| `guarantee_matrix.csv` | Conditions under which security guarantees transfer to agent systems |
| `gates.csv` and `residual_claims.csv` | Validation criteria and claims that remain supported |
| `cited_and_coded_studies.csv` | Bibliographic metadata for studies cited or coded in the review |
| `references.csv` | Manuscript references and citation keys |

## Access and reuse

For materials outside the public files, contact the corresponding author. Availability depends on the underlying data licences. Check the repository licence before redistributing files. When using a result from an individual study, cite the original study as well.

## Authors and affiliations

Shahram Hamza Manzoor<sup>a, b, c</sup> · Zhao Zhang<sup>a, b, c</sup> · Arshed Ahmed<sup>a, b, c</sup> · Shahinza Manzoor<sup>d</sup> · Zhanjiang Zhu<sup>e</sup> · Yuan Niu<sup>f, g</sup> · Jian Xu<sup>h</sup>

- **a** College of Engineering, China Agricultural University, Beijing 100083, China
- **b** Key Laboratory of Smart Agriculture System Integration, Ministry of Education, Beijing 100083, China
- **c** Key Laboratory of Agricultural Information Acquisition Technology, Ministry of Agriculture and Rural Affairs, Beijing 100083, China
- **d** Dr. A. Q. Khan Institute of Computer Sciences and Information Technology (KICSIT), Kahuta, Rawalpindi, Pakistan
- **e** Institute of Agricultural Equipment, Xinjiang Academy of Agricultural Sciences, Urumqi 830091, China
- **f** Lanzhou Agro-Technical Research and Popularization Center, Lanzhou 730010, China
- **g** Lanzhou Academy of Agricultural Sciences, Lanzhou 730010, China
- **h** National Navel Orange Engineering Research Center, School of Life Sciences, Gannan Normal University, Ganzhou 341000, Jiangxi, China

**First author** — Shahram Hamza Manzoor · [ORCID 0009-0000-9570-5510](https://orcid.org/0009-0000-9570-5510)  
**Corresponding author** — Zhao Zhang · [zhaozhangcau@cau.edu.cn](mailto:zhaozhangcau@cau.edu.cn)

## How to cite

Please cite the review when using the evidence coding, analyses or figures. For reproducibility, also record the link to the exact GitHub commit you used.

> Manzoor, S. H., Zhang, Z., Ahmed, A., Manzoor, S., Zhu, Z., Niu, Y., & Xu, J. (2026). *A systematic review of how autonomy changes cybersecurity risk in large language model agents and where security enforcement should sit* [Unpublished manuscript, version 22].

### BibTeX

```bibtex
@unpublished{Manzoor2026AutonomySecurity,
  author = {Manzoor, Shahram Hamza and
            Zhang, Zhao and
            Ahmed, Arshed and
            Manzoor, Shahinza and
            Zhu, Zhanjiang and
            Niu, Yuan and
            Xu, Jian},
  title  = {A systematic review of how autonomy changes cybersecurity risk in large language model agents and where security enforcement should sit},
  year   = {2026},
  note   = {Unpublished manuscript, version 22}
}
```
