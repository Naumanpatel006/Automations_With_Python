# Python Automation – Learning Notes

## 1. Introduction to Python Automation

Python automation means using Python programs to perform repetitive tasks automatically instead of doing them manually.

Examples:
- Extracting information from websites.
- Reading and organising PDF files.
- Working with Excel and CSV files.
- Collecting data from websites.
- Automating browser activities.

The main objective is to save time, reduce manual work and improve efficiency.

---

## 2. Important Python Libraries

| Library | Purpose |
|---|---|
| Pandas | Data manipulation and analysis |
| Requests | Sending HTTP requests to websites |
| BeautifulSoup | Extracting information from HTML |
| lxml | Parsing HTML and XML |
| Camelot | Extracting tables from PDF files |
| Selenium | Automating browser interactions |
| Playwright | Browser automation and testing |

### Installing libraries

```bash
python -m pip install pandas
python -m pip install requests
python -m pip install beautifulsoup4
python -m pip install lxml
python -m pip install camelot-py
```

Note: The package installation name and Python import name can sometimes be different.

For example:

```python
pip install camelot-py
```

But the import is:

```python
import camelot
```

---

## 3. Pandas

Pandas is a Python library used for data manipulation and analysis.

It allows us to:
- Read CSV and Excel files.
- Extract tables from HTML.
- Filter and organise datasets.
- Analyse structured data.

Importing Pandas:

```python
import pandas as pd
```

### Reading HTML tables

Pandas provides a method called `read_html()` to extract tables from HTML content.

Example:

```python
import pandas as pd

tables = pd.read_html("website_url")

print(tables[0])
```

Important points:

- `read_html()` searches for HTML tables.
- It returns a list of DataFrames.
- Each extracted table becomes a DataFrame.
- `tables[0]` accesses the first table.
- `len(tables)` tells us how many tables were extracted.

### Useful DataFrame operations

```python
print(tables[0].head())      # First five rows
print(tables[0].columns)     # Column names
print(tables[0].shape)       # Rows and columns
print(len(tables))           # Number of tables
```

---

## 4. Requests Library

Requests allows Python to communicate with websites using HTTP.

For example, when we open a website, our browser sends a request to the server. The server responds with the requested information.

Python can perform a similar operation using Requests.

### Example

```python
import requests

url = "https://example.com"

response = requests.get(url)

print(response.status_code)
print(response.text)
```

### Important concepts

| Concept | Meaning |
|---|---|
| GET | Requests information from a server |
| POST | Sends information to a server |
| Response | Information returned by the server |
| Status code | Indicates the result of an HTTP request |
| Headers | Additional information sent with a request |
| Timeout | Maximum time allowed for a request |

### Common HTTP status codes

| Code | Meaning |
|---|---|
| 200 | Successful request |
| 301 | Permanent redirect |
| 403 | Access forbidden |
| 404 | Resource not found |
| 500 | Internal server error |

### User-Agent headers

Some websites restrict requests that do not identify themselves properly.

We can provide a User-Agent header:

```python
headers = {
    "User-Agent": "MyPythonScript/1.0"
}

response = requests.get(
    url,
    headers=headers,
    timeout=20
)
```

### Checking HTTP errors

```python
response.raise_for_status()
```

This raises an exception if the HTTP response indicates an unsuccessful status code.

---

## 5. HTML Fundamentals

HTML stands for HyperText Markup Language.

It defines the structure and content of webpages.

Example:

```html
<html>
<body>

    <h1>My Website</h1>

    <div class="product">
        <h2>MacBook Air</h2>
        <p class="price">€1200</p>
    </div>

</body>
</html>
```

### Important HTML elements

| Element | Purpose |
|---|---|
| `<html>` | Root element |
| `<body>` | Main webpage content |
| `<h1>` | Main heading |
| `<h2>` | Subheading |
| `<p>` | Paragraph |
| `<div>` | Container |
| `<a>` | Link |
| `<table>` | Table |
| `<tr>` | Table row |
| `<td>` | Table data cell |
| `<th>` | Table heading |

### HTML attributes

Attributes provide additional information about HTML elements.

Example:

```html
<p class="price">€1200</p>
```

Here:
- `p` is the HTML tag.
- `class` is the attribute.
- `price` is the attribute value.
- `€1200` is the text content.

Understanding HTML structure is important because web scraping involves locating and extracting specific elements.

---

## 6. Web Scraping

Web scraping is the process of automatically collecting information from websites using a program.

Example: Collecting product names and prices from an online store.

### Basic web scraping workflow

1. Identify the website.
2. Send an HTTP request.
3. Receive the HTML content.
4. Parse the HTML.
5. Find the required elements.
6. Extract the information.
7. Organise the data.
8. Save it into CSV or Excel.

### Static vs Dynamic websites

**Static websites**

The required information is already available in the HTML returned by the server.

Common tools:
- Requests
- BeautifulSoup
- Pandas

**Dynamic websites**

Some information is loaded using JavaScript after the initial webpage loads.

Common tools:
- Playwright
- Selenium
- APIs, when available

Requests alone might not retrieve information that is loaded later through JavaScript.

---

## 7. BeautifulSoup

BeautifulSoup is a Python library used to parse HTML and XML documents.

It helps us locate and extract specific webpage elements.

Installation:

```bash
python -m pip install beautifulsoup4
```

### Basic example

```python
from bs4 import BeautifulSoup

html = """
<div class="product">
    <h2>MacBook Air</h2>
    <p class="price">€1200</p>
</div>
"""

soup = BeautifulSoup(html, "html.parser")

product = soup.find("h2")

print(product.text)
```

Output:

```text
MacBook Air
```

### Important BeautifulSoup methods

| Method | Purpose |
|---|---|
| `find()` | Finds the first matching element |
| `find_all()` | Finds all matching elements |
| `select()` | Finds elements using CSS selectors |
| `select_one()` | Finds the first matching CSS selector |
| `.text` | Extracts text |
| `.get()` | Retrieves an attribute value |

### Finding elements using classes

```python
price = soup.find("p", class_="price")

print(price.text)
```

Note: We use `class_` because `class` is a reserved keyword in Python.

### CSS selectors

```python
soup.select("p.price")
```

This finds paragraph elements with the class `price`.

```python
soup.select("div.product h2")
```

This finds `h2` elements inside `div` elements with the class `product`.

---

## 8. XPath

XPath stands for XML Path Language.

It is used to locate specific elements in HTML and XML documents.

Think of XPath as providing directions to find an element within a webpage.

### Example HTML

```html
<html>
<body>

    <div class="student" id="student1">
        <h2>Nauman</h2>
        <p class="course">Computer Science</p>
        <p class="grade">A</p>
    </div>

    <div class="student" id="student2">
        <h2>Alex</h2>
        <p class="course">Software Engineering</p>
        <p class="grade">B</p>
    </div>

</body>
</html>
```

### Important XPath syntax

| Syntax | Meaning |
|---|---|
| `/` | Selects a direct child |
| `//` | Searches at any depth |
| `@` | Refers to an attribute |
| `[]` | Adds a condition |
| `text()` | Selects text inside an element |
| `.` | Refers to the current element |

### XPath examples

```xpath
//h2
```
Finds all h2 elements.

```xpath
//h2/text()
```
Extracts text from all h2 elements.

```xpath
//p[@class='grade']/text()
```
Extracts text from paragraphs with the class `grade`.

```xpath
//*[@id='student1']
```
Finds the element with ID `student1`.

```xpath
//div[@class='student']
```
Finds all student containers.

### Using XPath in Python

```python
from lxml import html

content = """
<div class="student">
    <h2>Nauman</h2>
    <p class="grade">A</p>
</div>
"""

tree = html.fromstring(content)

names = tree.xpath("//h2/text()")
grades = tree.xpath("//p[@class='grade']/text()")

print(names)
print(grades)
```

Output:

```text
['Nauman']
['A']
```

### XPath vs CSS Selectors

| CSS Selectors | XPath |
|---|---|
| `p.price` | `//p[@class='price']` |
| `#student1` | `//*[@id='student1']` |
| `div h2` | `//div//h2` |

Both are useful for locating HTML elements.

XPath is particularly useful when navigating complex HTML structures or selecting elements based on their text and relationships.

---

## 9. Camelot – Extracting Tables from PDFs

Camelot is a Python library used to extract tables from PDF documents.

It converts extracted tables into Pandas DataFrames.

### Installation

```bash
python -m pip install camelot-py
```

### Example

```python
import camelot

tables = camelot.read_pdf(
    "foo.pdf",
    pages="1"
)

print(tables)
```

### Understanding the code

| Code | Purpose |
|---|---|
| `import camelot` | Imports the library |
| `read_pdf()` | Reads the PDF and extracts tables |
| `pages='1'` | Extracts tables from page 1 |
| `tables` | Stores the extracted tables |

### Displaying extracted tables

```python
print(len(tables))
print(tables[0].df)
```

- `len(tables)` tells us how many tables were extracted.
- `tables[0]` accesses the first extracted table.
- `.df` returns that table as a Pandas DataFrame.

### Exporting tables

Export all extracted tables:

```python
tables.export(
    "foo.csv",
    f="csv",
    compress=True
)
```

This exports the extracted tables as CSV files inside a compressed ZIP archive.

Export only the first table:

```python
tables[0].to_csv("foo.csv")
```

This saves the first extracted table as a CSV file.

**Note:** Camelot works with text-based PDFs. It does not directly extract tables from scanned image-only PDFs.

---

## 10. Web Scraping vs APIs

Both approaches allow us to collect information from websites, but they work differently.

| Web Scraping | API |
|---|---|
| Extracts information from webpages | Retrieves information through defined endpoints |
| Usually works with HTML | Often returns JSON |
| Depends on webpage structure | Uses structured responses |
| Can break when webpage layouts change | Often provides documented interfaces |

Example API response:

```json
{
    "home_team": "Barcelona",
    "away_team": "Real Madrid",
    "score": "2-1"
}
```

Whenever an appropriate and authorised API is available, it is generally preferable to scraping the webpage.

---

## 11. Common Errors and Solutions

| Error | Possible solution |
|---|---|
| `ModuleNotFoundError` | Install the missing package |
| `ImportError: lxml` | Install lxml |
| `HTTP 403` | Check website access restrictions and request headers |
| `HTTP 404` | Check the URL |
| `Module not resolved` in VS Code | Check the selected Python interpreter |
| `FileNotFoundError` | Check the PDF or file path |
| `AttributeError` | Check whether the method or attribute exists |

### Installing packages using the correct Python interpreter

```bash
python -m pip install package_name
```

Using `python -m pip` helps ensure that packages are installed for the Python interpreter associated with that command.

---

## 12. Responsible Web Scraping

When scraping real websites:

- Check the website's Terms of Service.
- Respect its robots.txt crawling guidance.
- Avoid excessive requests.
- Respect rate limits and access restrictions.
- Avoid collecting private or sensitive personal information.
- Do not bypass CAPTCHAs, logins or other access controls.
- Consider copyright and permitted reuse of collected information.

---

## 13. Learning Progress and Next Steps

### Topics covered

- [x] Python automation introduction
- [x] Pandas basics
- [x] Reading HTML tables with Pandas
- [x] Requests and HTTP requests
- [x] HTTP status codes
- [x] HTML fundamentals
- [x] BeautifulSoup basics
- [x] Web scraping fundamentals
- [x] XPath basics
- [x] Camelot PDF extraction

### Topics to learn next

- [ ] CSS selectors in more detail
- [ ] BeautifulSoup practical projects
- [ ] Python loops and data extraction
- [ ] Pagination and multiple-page scraping
- [ ] Exception handling
- [ ] Exporting data to Excel
- [ ] Selenium and Playwright
- [ ] Working with APIs
- [ ] Building complete automation projects

---

## Personal Learning Notes

**Main takeaway:**

Python automation is about understanding a task, breaking it into smaller steps and using Python libraries to perform those steps automatically.

For web scraping, the basic process is:

`Request → Receive HTML → Parse HTML → Extract Data → Organise Data → Export Data`

I want to focus on understanding the logic behind each operation rather than simply memorising code.

This document will serve as my personal reference as I continue learning Python automation.