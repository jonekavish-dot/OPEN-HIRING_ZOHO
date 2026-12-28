# Day 2 – Development Environment Setup & Verification

**Challenge:** BIT Open Hiring Challenge – Challenge ID 22 (Zoho Coding / Hiring Challenges)  
**Domain:** Domain 2 – Software Development & Cloud Technologies  
**Week:** 1 (Day 2 of 5)  
**Verification Date:** `2026-12-28`  

---

## 1. Objective

Verify the existing local Python, Visual Studio Code, Git, and GitHub environment on Windows 11 without unnecessary reinstallation, and confirm successful execution of a test Python script (`Day-02/test_program.py`).

---

## 2. Environment Specifications

| Component | Verified Version / Details | Status |
| :--- | :--- | :---: |
| Operating System | Windows 11 (`Windows-11-10.0.26300-SP0`) | Verified |
| Python | `Python 3.14.3` (`MSC v.1944 64 bit (AMD64)`) | Verified |
| Python Executable | `C:\Users\KAVISH\AppData\Local\Python\pythoncore-3.14-64\python.exe` | Verified |
| Visual Studio Code | `1.149.0` (commit `fd90a6deb021003d28f232fd2199a70348aa3d28`, x64) | Verified |
| VS Code Python Extension | `ms-python.python@2026.14.0` | Verified |
| VS Code Pylance Extension | `ms-python.vscode-pylance@2026.4.1` | Verified |
| VS Code Debugpy Extension | `ms-python.debugpy@2026.6.0` | Verified |
| VS Code Python Envs Extension | `ms-python.vscode-python-envs@1.46.0` | Verified |
| Git | `git version 2.53.0.windows.1` | Verified |
| Git Default Branch | `main` | Verified |
| Git Credential Helper | `manager` (Git Credential Manager) | Verified |
| Git User Name | `jonekavish-dot` | Verified |
| Git User Email | Configured globally *(redacted in documentation for privacy)* | Verified |
| GitHub CLI (`gh`) | `gh version 2.93.0 (2026-05-27)` | Verified |
| GitHub Authentication | Authenticated to `github.com` as `jonekavish-dot` via HTTPS / keyring *(token redacted)* | Verified |
| Target GitHub Repository | `https://github.com/jonekavish-dot/OPEN-HIRING_ZOHO` (`PUBLIC`) | Verified |

---

## 3. Verification Commands Used

```powershell
# Python installation and path
python --version
where.exe python
py --version

# Python interpreter details
python -c "import sys, platform; print(sys.executable); print(platform.platform()); print(sys.version)"

# Visual Studio Code and Python extensions
code --version
code --list-extensions --show-versions | Select-String -Pattern "ms-python"

# Git installation and configuration
git --version
git config --list --show-origin

# GitHub CLI and connectivity (no tokens exposed)
gh --version
gh auth status
gh repo view jonekavish-dot/OPEN-HIRING_ZOHO --json name,url,visibility,isEmpty,defaultBranchRef

# Run verification program
python Day-02/test_program.py
```

---

## 4. Actual Verification Results

### Python & Tooling Check Summary

- `python --version` returned `Python 3.14.3`
- `py --version` returned `Python 3.14.3`
- `where.exe python` showed:
  - `C:\Users\KAVISH\AppData\Local\Microsoft\WindowsApps\python.exe`
  - `C:\Users\KAVISH\AppData\Local\Python\bin\python.exe`
- `code --version` returned `1.149.0`
- All four core Python VS Code extensions (`ms-python.python`, `ms-python.vscode-pylance`, `ms-python.debugpy`, `ms-python.vscode-python-envs`) are installed.
- `git --version` returned `git version 2.53.0.windows.1`.
- `gh auth status` confirmed active keyring authentication for `jonekavish-dot` (HTTPS protocol). Token value intentionally omitted.
- `gh repo view jonekavish-dot/OPEN-HIRING_ZOHO` confirmed the repository exists, is `PUBLIC`, and was initially empty (`isEmpty: true`).

### Execution Output of `Day-02/test_program.py`

```text
=======================================================
ZOHO CHALLENGE - DAY 2: ENVIRONMENT VERIFICATION
=======================================================
Python Version : 3.14.3
Executable     : C:\Users\KAVISH\AppData\Local\Python\pythoncore-3.14-64\python.exe
Operating Sys  : Windows 11
-------------------------------------------------------
Sample List    : [1, 2, 3, 4, 5]
Sum of List    : 15
Status         : Python environment is working correctly!
=======================================================
```

---

## 5. Issues Encountered & Resolution

| Issue | Details | Resolution |
| :--- | :--- | :--- |
| Multiple `python.exe` paths in `where.exe python` | Both the WindowsApps execution alias and `C:\Users\KAVISH\AppData\Local\Python\bin\python.exe` appear in `PATH`. | Verified via `sys.executable` that `python` cleanly resolves to the real 64-bit Python 3.14.3 installation (`pythoncore-3.14-64\python.exe`). No reinstallation needed. |
| System `init.defaultbranch` vs user config | System config sets `master`, while user global config sets `main`. | Global user config takes precedence, ensuring new repositories initialize on `main`. |

No blocking setup errors were encountered.

---

## 6. Security & Privacy Check

- No passwords, Personal Access Tokens (PATs), OAuth tokens, or private credentials are recorded in this document or in any source file.
- Before uploading screenshots to `Evidences/`, visually check that tokens and personal credentials are hidden.

---

## 7. Evidence Checklist (Day 2)

| Suggested Filename | What to Capture | Status |
| :--- | :--- | :---: |
| `Evidences/Day-02-Python-Version.png` | Terminal showing `python --version`, `git --version`, `code --version` | Uploaded |
| `Evidences/Day-02-VSCode-Environment.png` | VS Code Extensions pane showing installed Python extensions | Uploaded |
| `Evidences/Day-02-Test-Program.png` | Terminal execution output of `python Day-02/test_program.py` | Uploaded |
