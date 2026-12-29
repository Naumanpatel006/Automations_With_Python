Python Automation — Learning Log
A hands-on learning repository documenting my progress with Python automation. The current exercises focus on retrieving information from web pages, extracting tables from HTML and PDF files, and saving structured data for further analysis.

This repository is a learning project: each section records what the code does, why a particular library is used, and what I learned while troubleshooting it.
Learning goals
- Understand how a Python script communicates with websites over HTTP.
- Extract HTML tables and work with the resulting Pandas DataFrames.
- Extract tabular data from text-based PDF documents using Camelot.
- Export extracted data to CSV files for later analysis.
- Practise reading tracebacks, identifying missing dependencies, and checking that VS Code uses the intended Python interpreter.
Tools and libraries
Tool / library	What I use it for
Python	Writing and running the automation scripts.
requests	Sending HTTP requests and receiving web-page responses.
pandas	Reading HTML tables and working with tabular data as DataFrames.
lxml	Parsing HTML for pandas.read_html().
camelot-py	Detecting and extracting tables from text-based PDF files.
VS Code	Writing, running, and debugging the scripts.
Setup
Use the same Python interpreter in the terminal and in VS Code. Installing packages with python -m pip helps ensure that they are installed into the interpreter used by the python command.
python -m pip install pandas requests lxml camelot-py
To check which Python interpreter is running:
python --version
python -m pip --version
In VS Code, use Ctrl + Shift + P → Python: Select Interpreter and select the environment you use in the terminal.
Exercise 1 — Extracting tables from a web page
Goal
Retrieve a web page, read its HTML, and extract any HTML tables into Pandas DataFrames.
Example
import pandas as pd
import requests
from io import StringIO

url = "https://en.wikipedia.org/wiki/The_Simpsons#Release"

headers = {
    "User-Agent": "PythonAutomationLearning/1.0 (educational project)"
}

# 1. Send an HTTP GET request to retrieve the web page.
response = requests.get(url, headers=headers, timeout=20)

# 2. Raise an exception if the server returned an unsuccessful status code.
response.raise_for_status()

# 3. Wrap the HTML string in a file-like object and extract its tables.
tables = pd.read_html(StringIO(response.text))

# 4. read_html() returns a list of DataFrames, one for each detected table.
print(f"Number of tables found: {len(tables)}")

if tables:
    print(tables[0].head())
How the process works
1. Import libraries: Pandas handles the data; Requests handles the HTTP request; StringIO makes the returned HTML string available as a file-like input.
2. Set the URL and headers: The URL identifies the page. The User-Agent header identifies the script to the server. A User-Agent does not guarantee that a website will allow a request.
3. Send the request: requests.get() sends an HTTP GET request and stores the server's response in response.
4. Check the response: response.raise_for_status() raises an exception for an unsuccessful HTTP status, rather than allowing the script to continue as though the request succeeded.
5. Read the HTML tables: response.text contains the response body. StringIO(...) wraps that text, and pd.read_html() finds HTML tables and returns them as a list of DataFrames.
6. Inspect the result: len(tables) counts the detected tables, tables[0] accesses the first table, and .head() displays its first five rows.
Important concepts learned
- HTTP GET: A request method used to retrieve a resource from a server.
- HTTP status codes: For example, 200 means success, while 403 means the server understood the request but refused access.
- Exception handling: raise_for_status() makes unsuccessful HTTP responses visible as errors.
- DataFrame: A two-dimensional Pandas data structure with rows and columns.
- List indexing: Python uses zero-based indexing, so tables[0] is the first table.
Troubleshooting notes
- A ModuleNotFoundError means the required package is not available in the active Python environment. Install it with python -m pip install <package> and check the VS Code interpreter.
- An HTTP 403 Forbidden response is a server-side access refusal. A descriptive User-Agent can help identify a script, but it does not override a website's access rules. Follow the website's terms and use an accessible data source where necessary.
- The #Release part of the URL is a browser fragment. It points to a section of the page in a browser; it does not make read_html() extract only that section. read_html() searches the supplied HTML for tables.
Exercise 2 — Extracting tables from a PDF
Goal
Read a PDF, extract tables from a selected page, inspect the extracted data, and save it as CSV.

Place a sample PDF named foo.pdf in the same directory as the script, or replace the filename with the correct path to your PDF.
Example
import camelot

# Read tables from page 1 of the PDF.
tables = camelot.read_pdf("foo.pdf", pages="1")

# Show a summary of the extracted tables.
print(tables)
print(f"Number of tables found: {len(tables)}")

# Inspect the first table as a Pandas DataFrame.
if tables:
    print(tables[0].df)
How the process works
1. Import Camelot: import camelot makes the PDF table-extraction library available.
2. Read the PDF: camelot.read_pdf("foo.pdf", pages="1") asks Camelot to inspect page 1 and extract tables it can detect.
3. Store the result: The returned tables object is a TableList — a collection of extracted table objects.
4. Inspect the result: print(tables) gives a summary, such as the number of tables found. len(tables) returns that count.
5. Access a table: tables[0] selects the first extracted table. Its .df property exposes the table as a Pandas DataFrame.
Exporting the extracted tables
Camelot offers two useful export approaches. They serve slightly different purposes, so use separate output names rather than writing both to the same file path.

Option A — Export every extracted table:
tables.export("all_tables.csv", f="csv", compress=True)
This exports all detected tables as CSV files and bundles them into a ZIP archive when compress=True is used. This is useful when a PDF contains multiple tables or tables across multiple pages.

Option B — Export only the first extracted table:
if tables:
    tables[0].to_csv("first_table.csv")
This writes only the first table to a regular CSV file. It is useful when I only need one particular table.
Important concepts learned
- read_pdf(): Reads a PDF and attempts to detect tables on the requested page or pages.
- pages="1": Selects page 1. Multiple pages can be supplied, for example pages="1,2,3".
- TableList: The collection returned by Camelot. Each item represents an extracted table.
- .df: Gives access to the extracted table as a Pandas DataFrame.
- .to_csv(): Exports one table to a CSV file.
- .export(): Exports all extracted tables. With compress=True, the CSV outputs are bundled into a ZIP archive.
Limitation
Camelot is designed for text-based PDFs, where the table text can be selected in a PDF viewer. A scanned PDF that consists only of page images generally needs an OCR-based approach before its contents can be extracted as text.
Suggested repository structure
python-automation-learning/
├── README.md
├── Automation_01.py       # HTML table extraction exercise
├── pdf_extraction.py      # PDF table extraction exercise
├── foo.pdf                # Local sample PDF (optional; check usage rights)
└── exports/               # Generated CSV/ZIP output (optional)
The filenames above are suggestions. Adjust them to match the actual files in the repository. Avoid committing private, confidential, or copyrighted sample documents unless you have permission to share them.
Current progress
- [x] Install and import Pandas.
- [x] Use requests to retrieve HTML from a URL.
- [x] Understand HTTP GET requests, response objects, status codes, and raise_for_status().
- [x] Use StringIO with pandas.read_html() to extract HTML tables.
- [x] Install and import Camelot.
- [x] Read tables from a selected PDF page with camelot.read_pdf().
- [x] Inspect extracted tables and access the Pandas DataFrame through .df.
- [x] Export one table or all extracted tables to CSV.
Next things to practise
- Compare Camelot's table extraction methods on PDFs with and without visible cell borders.
- Inspect table.parsing_report and manually verify extraction quality.
- Clean column names and data types with Pandas after extraction.
- Add error handling for missing files, empty extraction results, and invalid input paths.
- Organise the scripts so that input files and generated output files are kept in separate folders.
References
- Pandas documentation — read_html
- Requests documentation
- Camelot documentation
- Camelot quickstart — reading and exporting PDF tables
Learning notes are updated as new Python automation topics and exercises are completed.