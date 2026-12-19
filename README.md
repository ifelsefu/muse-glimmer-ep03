# Muse-Glimmer-1.5-30B — Ready-to-Download Agent Templates & Real-World Use Cases

> **ifelsefu — Muse Series, Episode 3**  
> Turn your local **Meta Muse-Glimmer-1.5-30B** + **Open WebUI** setup into specialized, personalized AI agents using ready-to-download JSON templates and Python automation scripts.

## Series Links
- **Episode 1 (PC Specs & Install):** [github.com/ifelsefu/muse-glimmer-ep01](https://github.com/ifelsefu/muse-glimmer-ep01)
- **Episode 2 (Open WebUI, Vision & RAG):** [github.com/ifelsefu/muse-glimmer-ep02](https://github.com/ifelsefu/muse-glimmer-ep02)

## 1. Included Agent Templates (`templates/`)

| File | Agent Persona | Best For |
| :--- | :--- | :--- |
| `01_code_reviewer.json` | **Senior Code Reviewer** | Catching bugs, security flaws, refactors & unit tests |
| `02_personal_rag_assistant.json` | **Personal Knowledge & RAG** | Answering strictly from your local `#Knowledge` PDFs & notes |
| `03_meeting_and_doc_summarizer.json` | **Meeting & Doc Summarizer** | Executive summaries, decisions, owners & deadlines |
| `04_devops_and_sql_copilot.json` | **DevOps, Linux & SQL Copilot** | Safe Docker, Bash, Terraform & SQL commands (dry-run first) |

## 2. One-Click Import into Open WebUI

Generate the combined Open WebUI preset file (or download `openwebui_muse_presets.json` directly from this repo):

```bash
python3 scripts/export_openwebui_presets.py
```

Then in **Open WebUI (`http://localhost:3000`)**:
1. Go to **Workspace → Models**
2. Click **Import Models** and select `openwebui_muse_presets.json`
3. All 4 personalized Muse agents appear immediately in your model selector!

## 3. Run Any Template from Python / CLI

```bash
pip install requests

# Review any local source file with the Code Reviewer template
python3 python/run_template.py --template 01_code_reviewer --input my_script.py --prompt "Review for security issues"

# Batch-summarize an entire folder of local .md / .txt notes into SUMMARY_REPORT.md
python3 python/batch_summarize.py ./my_notes --out SUMMARY_REPORT.md
```

## 4. Offline Unit Tests

```bash
python3 -m unittest discover -s tests -v
```

---

*ifelsefu — The Kung-Fu of if / else. WAH-TAH!* 🥋
