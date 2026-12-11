<p align="center">
  <img src="docs/banner.png" alt="Python ATM System — Foundational Python CLI" width="100%" />
</p>

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-F97316?style=flat-square&labelColor=252A35" alt="License: MIT" /></a>
  <img src="https://img.shields.io/badge/Python-3.8%2B-FBBF24?style=flat-square&labelColor=252A35" alt="Python 3.8+" />
  <img src="https://img.shields.io/badge/Stage-Foundational%20Learning-A1A1AA?style=flat-square&labelColor=252A35" alt="Foundational Learning" />
</p>

## Overview

A foundational Python command-line ATM simulation written while building core programming fluency in Python functions, input validation, conditional control flow, and terminal menus.

---

## Implemented Features

- **Account Registration:** Creates a user record keyed by a validated 10-digit numeric mobile number and a 4-digit numeric PIN.
- **PIN Authentication:** Verifies mobile number lookup and matching 4-digit PIN before opening the ATM session menu.
- **Banking Session Menu:** Supports balance inquiry, deposit validation, overdraft-checked withdrawals, 4-digit PIN updates, and session logout.

---

## Technology Stack

- **Language:** Python 3 (standard library only: `json`, `time`)
- **Interface:** Interactive Command-Line Interface (`input` / `print`)

---

## Workflow

```mermaid
flowchart LR
    Start["Main Menu (1-3)"] --> Reg["Create Account (10-digit Mobile + 4-digit PIN)"]
    Start --> Auth["PIN Login Verification"]
    Auth --> Session["ATM Session Loop"]
    Session --> Bal["Check Balance"]
    Session --> Dep["Deposit Amount"]
    Session --> Wdr["Withdraw (Balance Check)"]
    Session --> Pin["Update 4-Digit PIN"]
```

---

## Installation & Usage

No external packages are required. Run directly with Python 3:

```bash
git clone https://github.com/Sujal-Sharma-Codes/atm-system.git
cd atm-system
python atm_system.py
```

---

## Project Structure

```text
atm-system/
├── docs/
│   └── banner.png
├── atm_system.py
├── .gitignore
├── LICENSE
└── README.md
```

---

## Known Limitations

- **In-memory session storage in current script:** Although `load_data()` and `save_data()` helper functions for `users.json` are defined at the top of [`atm_system.py`](atm_system.py), line 18 reinitializes `users = {}`, and account mutations are not written back to `users.json` during execution.
- **Plaintext educational storage:** PINs are handled in plaintext without hashing or lockout protection; this repository is a beginner CLI learning exercise and is not intended for production security.

---

## Roadmap (Planned Cleanups)

- Wire `users = load_data()` without overwriting it on startup and invoke `save_data(users)` after account creation, deposits, withdrawals, and PIN changes.
- Move business logic out of interactive `input()` loops so unit tests can verify deposit/withdraw/PIN rules directly.

---

## License

Licensed under the [MIT License](LICENSE).
