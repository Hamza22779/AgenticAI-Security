# Submission and GitHub package (18 December 2026)

This package holds everything needed to submit the manuscript to *Computer Science Review* and to publish its companion repository on GitHub. It is built from manuscript v15 (8 December 2026), the latest version.

## Contents

| Folder | File | Purpose |
|---|---|---|
| `01_Main_manuscript/` | `15_2026-12-08_Manuscript_CSR_v15.docx` | Main manuscript (sole author, 17 figures, 142 references). |
|  | `15_2026-12-08_Cover_letter_CSR.docx` | Cover letter to the editor. |
|  | `11_2026-12-08_Highlights_CSR.docx` | Highlights (required by the journal). |
| `02_Supplementary_materials/` | `Supplementary_Data_S1-S4.xlsx` | The supplementary file cited in the manuscript as Supplementary Data S1–S4. Upload it to the journal as "Supplementary material". The first sheet, *Contents*, describes every sheet. |
| `03_GitHub_repository/` | `autonomy-security-review.zip` | The GitHub-ready repository. Unzip it and upload the folder `autonomy-security-review` as it is. It opens with `README.md`. |
|  | `SHA256SUMS.txt` (top level) | Checksums of every file in this package. |

### Supplementary Data S1–S4 (journal file)

- **S1**: evidence coding of the 72 coded studies, with full-text check locators.
- **S2**: feature-isolation coding.
- **S3**: OpenAlex supplementary search, including the translated queries, the classifier decision for each of the 4,203 records, the blind validation sample with rationales, and the classifier and validation statistics.
- **S4**: title and abstract decisions for the 1,224 Scopus publications, with rationales and code definitions.

### GitHub repository (public file)

- `README.md` with an embargo statement: the data are available on reasonable request, and the full material will be added after acceptance.
- `supplementary/` with Tables S1 to S4. S1 and S2 are complete. S3 is the 300-record validation sample, without titles or rationales. S4 gives the screening counts only.
- `figures/output/` with all 17 figures as SVG, PDF and 600 dpi PNG.
- `figures/src/` with the code that draws them.
- `analyses/`: five short scripts that recompute every reported number.
- `data/`: aggregate counts only.
- One command (`python run_all.py --figures`) re-runs everything and prints `ALL CHECKS PASSED`.
- `LICENSE`: "all rights reserved while under review". You can switch it to an open licence (MIT for code, CC BY 4.0 for data) after publication.

## What was left out on purpose, and why

| Left out | Why |
|---|---|
| Raw Scopus exports and full search files | Scopus terms do not allow redistribution, and they are the core of your search work. |
| Per-record screening ledger, screening batches and rationales (GitHub only) | These are your screening work. They go to the journal as S4, which reviewers see confidentially, but they stay off GitHub until acceptance. |
| Classifier decisions for all 4,203 OpenAlex records, retrieval scripts and raw OpenAlex responses (GitHub only) | This is your search pipeline. The decisions go to the journal as S3. The retrieval scripts and raw responses are left out everywhere (see the note on Section 2 below). |
| Manuscript Tables 1–16 as separate files | They are the text of the paper. Releasing them before publication would expose the paper's content. Add them after acceptance if you wish. |
| Audit and novelty notes, decision logs, expert-review and invitation material | These are internal working notes. |
| Old manuscript, figure and repository versions; drafts | Only the latest version is needed. |
| Claude working notes and build scripts | These are working tools and are not part of the paper's method. |

## Points to check before submitting

1. **Section 2, OpenAlex paragraph.** The manuscript says the translated queries, *the retrieval scripts and the raw responses* are provided as Supplementary Data S3. To keep your search pipeline private, this package includes the queries but not the scripts or raw responses. A suggested replacement for that sentence: "The translated queries are provided as Supplementary Data S3, and the retrieval scripts and raw responses are available from the author on request." If you prefer to include them, they can be added as a small extra file.
2. **S4 rationales.** The decisions and rationales in S4 are those recorded in the screening ledger. If your own reconciled decision file differs anywhere, send it and S4 can be updated.
3. **Data availability statement.** The manuscript still says "[repository and DOI to be added]". After you create the GitHub repository, replace that placeholder with its URL. A Zenodo DOI can follow on acceptance.
4. **Keep the GitHub repository private until acceptance.** Create it as a private repository now. You can share it with the editor or reviewers if they ask, and make it public after acceptance.

## How to upload to GitHub

1. On github.com, go to *New repository*. Name it `autonomy-security-review`, choose **Private**, and do not add a README, licence or .gitignore (the package already has them).
2. On the empty repository page, choose *uploading an existing file*. The web page accepts up to 100 files at a time, and the repository has 122, so upload in two rounds:
   - Round 1: drag in everything in the unzipped `autonomy-security-review` folder except `figures`, then commit.
   - Round 2: choose *Add file* > *Upload files*, drag in the `figures` folder, then commit.
3. Check that `README.md` is shown on the front page and that its links open.
4. Windows hides `.gitignore` by default. It is optional, so the upload works without it.
