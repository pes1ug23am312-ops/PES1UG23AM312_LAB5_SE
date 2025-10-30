# Lab 5: Static Code Analysis — Inventory System

## 🎯 Objective
To enhance Python code quality, security, and style by using **Pylint**, **Bandit**, and **Flake8** to identify and fix programming issues in the provided file `inventory_system.py`.  
The goal was to make the code clean, secure, and PEP 8–compliant.

---

## 🧰 Tools Used
- **Pylint** – for detecting logical errors, unused variables, and design issues.  
- **Bandit** – for identifying security vulnerabilities like unsafe functions and insecure file handling.  
- **Flake8** – for enforcing PEP 8 style guidelines and formatting rules.

---

## 🪲 Known Issues and Fixes

| Issue Type | Tool | Line No. | Description | Fix Approach |
|-------------|------|----------|--------------|---------------|
| Missing module docstring | Pylint | 1 | No module-level docstring present | Added an introductory docstring describing script purpose |
| Line too long (> 79 chars) | Flake8 | 51 | Exceeded PEP 8 line length | Broke long statements into multiple shorter lines |
| Use of f-string in logging | Pylint | 34, 49, 51, 79, 86, 104 | Logging used f-strings instead of lazy `%` formatting | Replaced with lazy formatting for better performance |
| Use of `global` statement | Pylint | 61 | Global variable used to modify `stock_data` | Refactored functions to pass and return data explicitly |
| Bare `except` clause | Pylint / Bandit | 19 | Caught all exceptions without specifying type | Replaced with `except KeyError:` and added logging |
| Dangerous `eval()` usage | Bandit | 59 | Executed arbitrary code via `eval` | Removed completely to prevent injection risk |
| Insecure file I/O | Bandit | 24–33 | Files opened without context manager | Used `with open(..., encoding='utf-8')` |
| Non-PEP 8 naming | Pylint | Many | Used CamelCase (`addItem`, `getQty`, etc.) | Renamed to snake_case (`add_item`, `get_qty`, etc.) |
| No main guard | Pylint | 61 | Script ran on import | Added `if __name__ == "__main__":` guard |
| Old-style string formatting | Pylint | 12 | Used `%` operator | Replaced with f-strings |

---

## 🧠 Reflection

### 1️⃣ Which issues were easiest / hardest to fix?
- **Easiest:** Fixing line-length and adding docstrings.  
- **Hardest:** Removing the `global` variable required redesigning how inventory data was shared among functions.

### 2️⃣ Were there any false positives?
No — every warning corresponded to a legitimate issue.

### 3️⃣ How would you integrate static analysis into real projects?
- Add `pylint`, `flake8`, and `bandit` checks in a **GitHub Actions** CI pipeline.  
- Use **pre-commit hooks** so code is linted automatically before commits.  
- Enable linters in IDE (VS Code / PyCharm) for real-time feedback.

### 4️⃣ What tangible improvements did you observe?
- Code became **more secure** (no `eval`, safe file I/O).  
- **Readability improved** through PEP 8 naming and shorter lines.  
- **Maintainability increased** with docstrings, validation, and structured logging.  
- **Robustness improved** with better exception handling and data checks.

---

## 🧾 Files Included

| File | Description |
|------|--------------|
| `inventory_system.py` | Original buggy file |
| `cleaned_inventory_system.py` | Cleaned & refactored version |
| `pylint_report.txt` | Pylint report for cleaned file |
| `bandit_report.txt` | Bandit report for cleaned file |
| `flake8_report.txt` | Flake8 report for cleaned file |
| `README.md` | Documentation with issues and reflections |

---

## 🧩 How to Run

```bash
# Install static analysis tools
pip install flake8 bandit pylint

# Run tools
pylint cleaned_inventory_system.py > pylint_report.txt
bandit -r cleaned_inventory_system.py > bandit_report.txt
flake8 cleaned_inventory_system.py > flake8_report.txt

# Execute cleaned program
python cleaned_inventory_system.py
