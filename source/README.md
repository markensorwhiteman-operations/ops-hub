# Rebuilding the document library

The Word templates and `docs.json` are generated from the Python content files in this folder.

| File | Contents |
|---|---|
| `docs_content.py` | Core templates, SOPs, checklists, recruitment pack and the `ra()` risk assessment helper |
| `ra2_content.py` | The second set of risk assessments |
| `policies_content.py`, `policies2_content.py` | Policy templates and the `pol()` helper |
| `packs_content.py` | Transport, food safety and HR packs |
| `commercial_content.py` | Commercial, procurement and commercial operations templates |
| `salesmkt_content.py` | Sales, marketing and brand templates, and the AI tools directory |
| `playbooks_content.py` | Playbooks |
| `tt_content.py` | 52 toolbox talks |
| `extra_docs.json` | The three presentations (the files themselves are in `docs/`) |
| `build_docs.py` | Builds every Word file and `docs.json` |

## Steps

1. Install the Word library: `pip install python-docx`
2. Edit the content file you need.
3. From this folder, run `python build_docs.py`. It writes the Word files to `site/docs/` and the index to `site/docs.json`.
4. Copy the new or changed Word files into the repository's `docs/` folder, and `site/docs.json` to the repository root as `docs.json`.
5. In `docs.json`, check that every presentation entry has a `file` value such as `docs/Production site strategy.pptx`.

Block types used in the content files: `h` (heading), `p` (paragraph), `note`, `ul`, `ol`, `fields`, `table`, `matrix` and `ra` (risk assessment rows).
