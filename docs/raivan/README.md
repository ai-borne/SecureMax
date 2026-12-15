# RAIVAN Docs

These are the business documents for RAIVAN Global. They are not app code.

| Folder | Contents |
|---|---|
| `brief/` | `RAIVAN_Assurance_Brief.pdf`, the 3-page company brief for clients |
| `catalogue/` | `RAIVAN_Audit_Task_Catalogue.xlsx`, the master list of tasks and **the single authority** (6 stages, 16 categories, 197 sub-categories, 4,250 tasks, plus the "Core method" sheet). Also `RAIVAN_Assurance_Framework.html`, the interactive view of that catalogue. |
| `curriculum/` | `RAIVAN_Curriculum_Guide.md` (**read this first** before any curriculum work), with lessons under `core/` and later `stage-1/` … `stage-6/` |
| `partner/` | The pack for referral partners: answers to a partner's four questions, the one-page commitments sheet, the **confidential** fee schedule (never published) and a fictional sample report (Amaltas Farm). Edit the `.md` files, then rebuild each PDF with `python source/partner_pdf.py partner/<file>.md partner/<file>.pdf` (needs reportlab). |
| `source/` | The build scripts and working data that regenerate the catalogue, the framework page and the brief. The India adaptation is in `source/india/india_overrides.py` and the CORE rows are in `source/core_method.py`. To rebuild, run `python india/india_build.py <copy of source/>` (needs openpyxl), then copy the xlsx files it produces into `catalogue/` and run `python lesson_tables.py` to refresh the task tables in the lessons. Catalogue changes after December 2026 go in `source/india/catalogue_update.py`. |

**Rules**
- Keep one current file per document. Git keeps the history.
- `~/Downloads/Raivan Docs` is only for files downloaded from the website.
- Source manuals are in `/cpp-pdfs/` and are used for background only. Never copy text from them into RAIVAN material.
