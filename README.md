# data/

Aggregate counts, figure data and citation metadata. The coded study-level data are in [`../supplementary/`](../supplementary).

| File | What it is |
|---|---|
| `search_and_deduplication_summary.json` | Aggregate counts of the Scopus searches and their deduplication: 1,598 exported rows, 1,229 distinct Scopus identifiers, 1,224 publications after five DOI merges, new and unique publications per search, and year, document-type and language distributions. |
| `screening_summary.json` | Title and abstract decisions for the 1,224 publications (used in Figs. 1 and 2). |
| `layer_counts.json` | Publications per layer of the agent stack, with the matching rules (Fig. 4). |
| `openalex_flow.json` | Aggregate flow of the supplementary OpenAlex search: hits, unique works, removals, screened records, classifier decisions and validation counts (Fig. 2, analysis 05). |
| `reported_contrasts.json` | Paired values reported by coded studies (Fig. 10). They are quoted, not re-analysed, and are comparable only within a study. |
| `guarantee_matrix.csv` | Guarantee-transfer verdicts for eleven guarantee families (Tables 5a and 5b, Fig. 12). |
| `gates.csv`, `residual_claims.csv` | Validation gates and residual claims (Tables 14 and 15, Fig. 17). |
| `cited_and_coded_studies.csv` | Citation metadata (authors, year, title, source, DOI; no abstracts) of every corpus publication that the manuscript cites or codes, with its reference number. |
| `references.csv` | The manuscript's reference list with citation keys (used by analysis 04). |
