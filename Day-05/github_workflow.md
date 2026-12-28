# Day 5 – GitHub Repository Workflow

**Challenge:** BIT Open Hiring Challenge – Challenge ID 22 (Zoho Coding / Hiring Challenges)  
**Domain:** Domain 2 – Software Development & Cloud Technologies  
**Week:** 1 (Day 5 of 5)  
**Date:** `2026-12-28`  
**GitHub Repository URL:** `https://github.com/jonekavish-dot/OPEN-HIRING_ZOHO`  
**Remote Clone URL:** `https://github.com/jonekavish-dot/OPEN-HIRING_ZOHO.git`  
**Default Branch:** `main`  

---

## 1. Mandatory Weekly Deliverable

> Create a GitHub repository and record baseline results.

Note: The prompt initially suggested naming the repository `Zoho-Coding-Challenges`. The local project folder uses `Zoho-Coding-Challenges/`, while the actual GitHub repository provided and used as `origin` is `https://github.com/jonekavish-dot/OPEN-HIRING_ZOHO`.

---

## 2. Step-by-Step Git & GitHub Workflow

1. **Verified project structure** (`Day-01/` through `Day-05/`, `Evidences/`, `README.md`, `Week-01-Baseline-Report.md`).
2. **Confirmed GitHub repository** via `gh repo view jonekavish-dot/OPEN-HIRING_ZOHO` (confirmed `PUBLIC` and initially empty).
3. **Initialized local Git repository** on branch `main`:
   ```powershell
   git init -b main
   ```
4. **Configured remote origin:**
   ```powershell
   git remote add origin https://github.com/jonekavish-dot/OPEN-HIRING_ZOHO.git
   ```
5. **Added `.gitignore`** to exclude Python cache files (`__pycache__/`, `*.pyc`), virtual environments (`.venv/`, `venv/`), `.env`/secret files, IDE metadata, and OS files.
6. **Staged and committed Week 1 work incrementally** by day:
   ```powershell
   git add .gitignore Day-01
   git commit -m "Complete Day 1 Python and logic baseline assessment"

   git add Day-02
   git commit -m "Verify Python development environment"

   git add Day-03
   git commit -m "Complete Python variables and input output exercises"

   git add Day-04
   git commit -m "Complete conditional and loop programming exercises"

   git add Day-05 Evidences README.md Week-01-Baseline-Report.md
   git commit -m "Finalize Zoho Week 1 baseline repository"
   ```
7. **Push to GitHub (`main` branch):**
   ```powershell
   git push -u origin main
   ```
8. **Verify published repository and commit history:**
   ```powershell
   git status
   git log --oneline --decorate
   git ls-remote origin
   ```

---

## 3. Recorded Commit History (Prior to Final Commit)

| Commit Hash | Message | Contents |
| :--- | :--- | :--- |
| `6b6722f` | `Complete Day 1 Python and logic baseline assessment` | `.gitignore`, `Day-01/` (assessment, answer key, fundamentals script, 5 starter exercises, logical reasoning) |
| `89d3a65` | `Verify Python development environment` | `Day-02/` (`environment_setup.md`, `test_program.py`) |
| `21c22da` | `Complete Python variables and input output exercises` | `Day-03/` (3 Python programs + `baseline_report.md`) |
| `942b003` | `Complete conditional and loop programming exercises` | `Day-04/` (5 Python programs + `baseline_report.md`) |
| *Finalizing commit* | `Finalize Zoho Week 1 baseline repository` | `Day-05/`, `Evidences/README.md`, `README.md`, `Week-01-Baseline-Report.md` *(run `git log --oneline` after push to view its exact hash)* |

---

## 4. Security & Repository Hygiene Check

- No `__pycache__/`, `.venv/`, `.env`, tokens, or passwords are tracked.
- `.gitignore` is committed at the repository root.
- Screenshots will be added manually under `Evidences/` after verifying no credentials appear.

---

## 5. Evidence Checklist (Day 5)

| Suggested Filename | What to Capture | Status |
| :--- | :--- | :---: |
| `Evidences/Day-05-Git-Commit-Push.png` | Terminal showing `git log --oneline` and push/status output | Uploaded |
| `Evidences/Day-05-GitHub-Repository.png` | Browser view of `https://github.com/jonekavish-dot/OPEN-HIRING_ZOHO` | Uploaded |
| `Evidences/Day-05-Week-01-Baseline-Report-Part1.png` | Rendered `Week-01-Baseline-Report.md` on GitHub (Part 1) | Uploaded |
| `Evidences/Day-05-Week-01-Baseline-Report-Part2.png` | Rendered `Week-01-Baseline-Report.md` on GitHub (Part 2) | Uploaded |
| `Evidences/Day-05-Week-01-Baseline-Report-Part3.png` | Rendered `Week-01-Baseline-Report.md` on GitHub (Part 3) | Uploaded |
