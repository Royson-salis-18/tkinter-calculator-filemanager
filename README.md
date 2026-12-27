# Tkinter Calculator & Modern File Manager (`tkinter-calculator-filemanager`)

Desktop Python **Tkinter** GUI suite containing a calculator (`main.py`) and a card-based file/PDF/CSV manager (`filemanager.py`) with JSON history tracking (`file_history.json`, `modern_file_history.json`).


## Real-World Application & Why It Exists

Desktop users frequently switch between quick calculations and inspecting local PDF/CSV files without wanting to open heavy browser tabs or office suites.

- **Problem solved**: Provides lightweight offline desktop tools with persistent file-access history.

---

## Architecture

![Architecture](docs/architecture.svg)

---

## Tech Stack

- Python, Tkinter, `pandas`, `PyPDF2`

---

## Setup & Usage

```bash
git clone https://github.com/Royson-salis-18/tkinter-calculator-filemanager.git
cd tkinter-calculator-filemanager
pip install pandas PyPDF2
python3 main.py         # Calculator
python3 filemanager.py  # Modern File Manager
```
