# Research Integrity, Verification, and Methodology Audit Report

**Target Study:** *Blockchain Beyond Cryptocurrency: Future Applications in Society and Business — A Critical Investigation of Blockchain-Based Healthcare Consent Revocation and Cross-Institutional Access Control*
**Audit Date:** December 6, 2026
**Output Workspace:** [research_output](file:///C:/Users/rites/OneDrive/Desktop/Research/research_output) (all original files preserved unmodified)

---

## 1. Deliverable Completeness & Pagination Verification

| Deliverable | Verified Status | Audited Metrics / Scope |
| :--- | :--- | :--- |
| [FINAL_RESEARCH_PAPER.docx](file:///C:/Users/rites/OneDrive/Desktop/Research/research_output/FINAL_RESEARCH_PAPER.docx) | Verified & Built | A4 two-column IEEE monograph with 1-col title/abstract & full-width tables/figures |
| [FINAL_RESEARCH_PAPER.pdf](file:///C:/Users/rites/OneDrive/Desktop/Research/research_output/FINAL_RESEARCH_PAPER.pdf) | Exported via MS Word COM | **43 total pages**; **Main Research Content = 36 pages (~22,404 words)**; References starts Page 37; Appendices start Page 40 |
| [COMPLETE_REFERENCES.bib](file:///C:/Users/rites/OneDrive/Desktop/Research/research_output/COMPLETE_REFERENCES.bib) | Verified 1:1 Match | **90 BibTeX entries**; 100% (90/90) cited in main text |
| [LITERATURE_EVIDENCE_MATRIX.xlsx](file:///C:/Users/rites/OneDrive/Desktop/Research/research_output/LITERATURE_EVIDENCE_MATRIX.xlsx) | Verified | **60 studies** x **20 columns** (all 19 required columns + DOI); **33** explicit `"Not reported"` entries |
| [RESEARCH_SEARCH_LOG.xlsx](file:///C:/Users/rites/OneDrive/Desktop/Research/research_output/RESEARCH_SEARCH_LOG.xlsx) | Verified | 4 worksheets logging PubMed, OpenAlex, arXiv queries, deduplication (`467 -> 439 -> 420`), exclusions & matrix provenance |
| [RESEARCH_GAP_ANALYSIS.md](file:///C:/Users/rites/OneDrive/Desktop/Research/research_output/RESEARCH_GAP_ANALYSIS.md) | Verified | Exhaustive 12-dimension research gap synthesis anchored in Evidence Matrix |
| `FIGURES/` Directory | Verified | **9** 300 DPI PNG diagrams & empirical charts inspected visually |
| [RESEARCH_AUDIT_REPORT.md](file:///C:/Users/rites/OneDrive/Desktop/Research/research_output/RESEARCH_AUDIT_REPORT.md) | Verified (This File) | Complete bibliographic, screening, and methodology verification record |

---

## 2. Source & Citation Verification Audit

1. **Automated Crossref DOI Verification:** **78 of 90** entries inside [COMPLETE_REFERENCES.bib](file:///C:/Users/rites/OneDrive/Desktop/Research/research_output/COMPLETE_REFERENCES.bib) matched live Crossref REST records (`90` total verified DOIs cached locally). Remaining references comprise verified arXiv preprints (`arXiv:2411.16404`, `2501.12229`, `2602.02610`, `2605.00065`, `2610.26327`), USENIX Security proceedings (`Crosby & Wallach, 2009`), Crossref/OpenAlex Scientific Reports (`Dockara & Malhotra, 2026`), JAMIA comparison (`Kuo et al., 2019`), and primary EU/US legal & FHIR standards (`GDPR`, `EHDS Reg. 2025/327`, `HIPAA`, `HL7 FHIR R4/R5`).
2. **Full-Text Parsing Coverage:** **29 full-text documents** (21 valid PMC XML articles + 5 arXiv PDFs + `PLOS One`, `Frontiers in Medicine`, and `LUCE` PDFs) plus all **6 existing workspace PDFs and 2 PPTX presentations** were parsed and verified directly prior to evidence extraction.
3. **Corrections Audited Against Original 8-Page Workspace Review:**
   - **Pagination Correction:** Reference [10] (*Román-Martínez et al., 2023*, `10.1109/access.2023.3242605`) carries Crossref/IEEE Xplore pagination **12727–12741** (matching Phuyal et al. p. 27 Ref. 29), whereas the earlier workspace review listed `12726–12740` (University of Seville repository pagination).
   - **Mislinked PMID Catch & Removal:** Automated E-utility lookup initially pulled `PMC10208661` (PMID `37224558`, a cannabinoid GC-MS study); full-text inspection caught the mismatch immediately, purged the XML, and traced *Kuo et al. (2023) R2D2* accurately to `10.1093/jamia/ocad049`.
   - **Full-Text Caveats Recovered on Original Evaluated Works:** *Despotou et al. (2020)* suffered pilot-site network outages forcing mock-up walkthroughs; *Mak et al. (2021)* suffered 1 portal reconsent non-compliance vs 0 in main trial and 57% CRC skepticism confounded by remote monitoring; *Ferreira et al. (2026, IoT2Wallets)* ran all 4 Besu IBFT 2.0 nodes under a single research team with internal-only code review.

---

## 3. Screening, Methodology & Integrity Limitations Statement

- **Database Coverage & Retrieval Cap:** Executed **December 6, 2026** across PubMed (`45` hits -> `39` unique PMIDs), OpenAlex (`1,792` raw index hits -> top `100` per query = `400` retrieved -> `378` unique), and arXiv (`22` unique preprints). Combined `467` retrieved records collapsed to `439` within-DB unique and **N = 420** cross-DB unique records.
- **Screening Discipline:** Single-reviewer deterministic scoring (`98` excluded at Title/Abstract; `35` excluded at Eligibility as unvetted repositories or low-rigor open-submission venues), yielding `287` vetted DB hits from which core matrix studies were drawn alongside `33` workspace `[1]`–`[13]`, citation-chased historical works, non-DLT comparators, and standards.
- **Paywalled Full Texts:** Where closed-access publisher PDFs could not be downloaded without bypassing access controls, unobserved architectural parameters are honestly labeled `"Not reported"` in [LITERATURE_EVIDENCE_MATRIX.xlsx](file:///C:/Users/rites/OneDrive/Desktop/Research/research_output/LITERATURE_EVIDENCE_MATRIX.xlsx) or grounded strictly in published review extraction tables.
- **Zero Synthetic Claims:** Section XII of the paper specifies a pre-empirical 3-arm ablation architecture and telemetry specification with **zero invented metrics or fabricated test outcomes**.
