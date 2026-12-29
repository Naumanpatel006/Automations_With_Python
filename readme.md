# Python Automation: Learning Log

A hands-on repository documenting my progress with Python automation: retrieving web pages, extracting tables from HTML and PDF files, and saving the data for further analysis.

## Contents

- [Learning goals](#learning-goals)
- [Tools](#tools)
- [Setup](#setup)
- [Exercise 1: Tables from a web page](#exercise-1-tables-from-a-web-page)
- [Exercise 2: Tables from a PDF](#exercise-2-tables-from-a-pdf)
- [Troubleshooting](#troubleshooting)
- [Progress](#progress)
- [Repository structure](#repository-structure)
- [References](#references)

## Learning goals

- Understand how a script communicates with websites over HTTP.
- Extract HTML tables and work with them as Pandas DataFrames.
- Extract tables from text-based PDFs using Camelot.
- Export extracted data to CSV.
- Read tracebacks, fix missing dependencies and use the correct interpreter in VS Code.

## Tools

| Tool | Used for |
| --- | --- |
| Python | Writing and running the scripts |
| `requests` | Sending HTTP requests and receiving responses |
| `pandas` | Reading HTML tables and working with DataFrames |
| `lxml` | Parsing HTML for `pandas.read_html()` |
| `camelot-py` | Extracting tables from text-based PDFs |
| VS Code | Editing, running and debugging |

## Setup

1. Create and activate a virtual environment:

   ```bash
   python -m venv .venv

   # Windows (PowerShell)
   .venv\Scripts\Activate.ps1

   # macOS / Linux
   source .venv/bin/activate
   ```

2. Install the dependencies:

   ```bash
   python -m pip install pandas requests lxml camelot-py
   ```

3. In VS Code, press `Ctrl + Shift + P`, choose **Python: Select Interpreter** and pick `.venv`.

Using `python -m pip` installs packages into the same interpreter that the `python` command runs.

## Exercise 1: Tables from a web page

**Goal:** download a web page and load its HTML tables into DataFrames.

```python
from io import StringIO

import pandas as pd
import requests

url = "https://en.wikipedia.org/wiki/The_Simpsons"
headers = {"User-Agent": "PythonAutomationLearning/1.0 (educational project)"}

# Send a GET request
response = requests.get(url, headers=headers, timeout=20)

# Stop here if the status code indicates an error
response.raise_for_status()

# Returns a list of DataFrames, one per table
tables = pd.read_html(StringIO(response.text))

print(f"Number of tables found: {len(tables)}")
print(tables[0].head())
```

### What I learned

- **HTTP GET** retrieves a resource from a server.
- **Status codes** describe the result: `200` means success, `403` means access was refused.
- **`raise_for_status()`** raises an exception for 4xx and 5xx responses, so the script doesn't carry on with an error page.
- **`StringIO`** wraps the HTML string in a file-like object, which `read_html()` expects.
- **`read_html()`** returns a list of DataFrames. It raises `ValueError` if it finds no tables.
- **URL fragments** such as `#Release` only move the browser to a section. They don't limit which tables `read_html()` reads.

## Exercise 2: Tables from a PDF

**Goal:** extract tables from a PDF page, inspect them and save them as CSV.

Place a sample file named `foo.pdf` in the folder you run the script from, or change the path.

```python
import camelot

# Read the tables on page 1 (use "1,2,3" for several pages)
tables = camelot.read_pdf("foo.pdf", pages="1")

print(f"Number of tables found: {len(tables)}")

if tables:
    # Each table exposes its data as a DataFrame
    print(tables[0].df)

    # Option A: export only the first table
    tables[0].to_csv("first_table.csv")

    # Option B: export every table, bundled in a ZIP archive
    tables.export("all_tables.csv", f="csv", compress=True)
```

### What I learned

- **`read_pdf()`** returns a `TableList`, a collection of the detected tables.
- **`.df`** gives access to a table as a Pandas DataFrame.
- **`.to_csv()`** exports one table, while **`.export()`** exports all of them.

> **Limitation:** Camelot works with text-based PDFs, where you can select the text in a viewer. Scanned pages need OCR first.

## Troubleshooting

| Problem | Likely cause | What to do |
| --- | --- | --- |
| `ModuleNotFoundError` | Package missing from the active environment | Install it with `python -m pip install <package>` and check the VS Code interpreter |
| `403 Forbidden` | The server refused the request | Send a descriptive `User-Agent`, follow the site's terms, or use another data source |
| `ValueError: No tables found` | The downloaded HTML has no readable table | Check `response.text`; the page may build its tables with JavaScript |
| Camelot finds no tables | Scanned PDF, or unsuitable extraction method | Check that the text is selectable, then try `flavor="stream"` |

## Progress

**Done**

- [x] Install and import Pandas and Camelot
- [x] Retrieve HTML with `requests`
- [x] Understand GET requests, response objects and status codes
- [x] Extract HTML tables with `read_html()`
- [x] Extract PDF tables with `read_pdf()`
- [x] Export tables to CSV

**Next**

- [ ] Compare the `lattice` and `stream` methods on PDFs with and without cell borders
- [ ] Check `table.parsing_report` and verify results manually
- [ ] Clean column names and data types with Pandas
- [ ] Handle missing files, invalid paths and empty results
- [ ] Separate input files from generated output

## Repository structure

```text
python-automation-learning/
├── README.md
├── Automation_01.py     # HTML table extraction
├── pdf_extraction.py    # PDF table extraction
├── foo.pdf              # Sample PDF (optional)
└── exports/             # Generated CSV/ZIP files (optional)
```

Don't commit private, confidential or copyrighted sample files without permission.

## References

- [pandas `read_html`](https://pandas.pydata.org/docs/reference/api/pandas.read_html.html)
- [Requests documentation](https://requests.readthedocs.io/)
- [Camelot documentation](https://camelot-py.readthedocs.io/)

---

*Updated as I complete new exercises.*