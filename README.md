# SCHOOL FEEDBACK TEXT ANALYSER

A Python project that imports school survey comments, normalizes text, 
identifies recurring topics with transparent keyword rules, exposes results through a 
FastAPI API, creates a PNG chart, and tests the behaviour with pytest.

PRESENTATION: [Presentation (PDF)](School Feedback Text Analyser - Nabila Abubakar.pdf) (can be found in repo's folder)

![API](./screenshots/api_1_sfa.jpg)

## Technologies
| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Algorithms | Tokenization and Keyword matching |
| Pandas | Importing and processing survey data |
| Matplotlib | Generating visual reports |
| FastAPI | Building the REST API |
| Pytest | Automated testing |

## FEATURES

1. **Survey import:** reads a CSV file using pandas.
2. **Text normalization:** lowercases text, removes URLs and punctuation, collapses whitespace, tokenizes, and filters common stop words.
3. **Keyword themes:** assigns comments to one or more themes using an editable dictionary.
4. **Visual report:** creates a horizontal bar chart of theme frequency.
5. **API:** uploads CSV data and returns a JSON summary or PNG chart.
6. **Tests:** checks cleaning, classification, summary counts, upload validation, API output, and chart generation.

Themes included: Sanitation, Transport, Teaching, Facilities, Food, Library, and Sports.

## SCREENSHOTS
API:
![API](./screenshots/api_1_sfa.jpg)
![API](./screenshots/api_2_sfa.jpg)
![API](./screenshots/api_3_sfa.jpg)

Interactive API:
![Interactive API](./screenshots/inter_api_sfa.jpg)

Docs:
![Docs](./screenshots/docs_sfa.jpg)
Health (Docs):
![Health (Docs)](./screenshots/docs_health_sfa.jpg)
Upload Feedback (Docs):
![Upload Feedback (Docs)](./screenshots/docs_upload_feedback_sfa.jpg)
![Upload Feedback (Docs)](./screenshots/docs_upload_feedback_2_sfa.jpg)
Summary (Docs):
![Summary (Docs)](./screenshots/docs_summary_sfa.jpg)
![Summary (Docs)](./screenshots/docs_summary_2_sfa.jpg)
Visual Report (Docs):
![Visual Report (Docs)](./screenshots/docs_visual_report_sfa.jpg)

Tests:
![Tests](./screenshots/test_sfa.jpg)
Coverage Report:
![Coverage Report](./screenshots/coverage_report_sfa.jpg)

PAGES:

Health Page:

![Health Page](./screenshots/health_sfa.jpg)

Analysis Summary Page:
![Analysis Summary Page](./screenshots/analysis_summary_sfa.jpg)
Visual Report Page:
![Visual Report Page](./screenshots/visual_report_sfa.jpg)

## PROJECT STRUCTURE

```text
school_feedback_analyser/
├── data/
│   └── sample_feedback.csv
├── school_feedback/
│   ├── __init__.py
│   ├── analysis.py
│   ├── api.py
│   ├── cli.py
│   └── report.py
├── tests/
│   ├── test_analysis.py
│   └── test_api.py
├── reports/
├── .gitignore
├── requirements.txt
└── README.md
```

## PROJECT PIPELINE
``` text
SURVEY CSV --> DATA IMPORT --> TEXT NORMALIZATION --> TOKENIZATION --> NOISE FILTERING --> KEYWORD ANALYSIS --> THEME DETECTION --> STATISTICAL SUMMARY --> REST API (--> JSON) & VISUAL REPORT (PNG CHART)
```

**SURVEY IMPORT:** This project uses pandas as it provides tools with structured datasets. 

**DATA IMPORT:** A CSV file is imported to be interpreted.

**TEXT NORMALIZATION:** Raw feedback usually contains inconsistent formatting and comments in the dataset communicate basically the same thing but while running the code, it may be interpreted as different strings. This is solved by using text normalization.

**TOKENIZATION:** Sentences are split into individual words to aid in sorting categories or themes by grouping words. Common words such as; the, are, is, we, he and she are stripped from the comments.

**NOISE FILTERING:** This project implements noise filtering rules. A response is considered empty if it does not contain meaningful words, noise if it contains less than two useful words and usable if it passes these chacks. The system does not automatically discard duplicate comments because a lot of responses saying the same thing might me an important signal

**KEYWORD ANALYSIS AND THEME DETECTION:** To identify recurring issues without manually reading every comment, this is done through keyword-based classification by grouping certain words under certain themes. For example; the theme sanitation will have the keywords “toilet”, “toilets”, “washroom”, “dirty”, “cleaning”.

**STATISTICAL SUMMARY/ANALYSIS:** The algorithm calculates several useful metrics, such as; total rows, usable comments, empty comments, noise comments, unmatched comments, duplicate comments, average rating and theme frequencies.

**VISUAL REPORT:** Matplotlib is used to create a horizontal bar chart. The chart displays identified themes, number of comments mentioning each theme and relative frequency of reported topics.

**REST API:** FastAPI is used to make the analysis accessible through HTTP endpoints, allowing the python script to be integrated with other applications. The API exposes four endpoints; /health (checks API health) , /feedback/upload (imports summary) , /analysis/summary (returns analysis)  and /reports/visual (generates visual report). A JSON response is received when requested at /analysis/summary.

**AUTOMATED TESTING WITH PYTEST:** There are two test files; tests/test_analysis.py and test/test_api.py. The analysis test checks for text normalization, tokenization, stop-word filtering, multiple theme classification, missing-column validation, empty and noise detection and statistical calculations. The API tests checks for health endpoint, invalid file uploads, successful CSV uploads, summary generation and visual report generation.

## REQUIREMENTS

- Python 3.10 or newer
- pip
- A terminal (Windows CMD, PowerShell, macOS Terminal, or Linux shell)

## SETUP

Open a terminal in this project folder.

### Windows CMD

```bat
py -m venv venv
venv\Scripts\activate
py -m pip install --upgrade pip
pip install -r requirements.txt
```

### macOS / Linux

```bash
python3 -m venv venv
source venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## Run the analysis

From the project root:

```bash
python -m school_feedback.cli data/sample_feedback.csv
```
This will:
Import the sample dataset
Normalize the comments
Identify themes
Calculate statistics
Print the analysis
Generate the visual report 

![API](./screenshots/api_1_sfa.jpg)

![API](./screenshots/api_2_sfa.jpg)

![API](./screenshots/api_3_sfa.jpg)

The command prints a JSON summary and creates:

`reports/feedback_report.png`

You can choose another output path:

```bash
python -m school_feedback.cli data/sample_feedback.csv --report reports/my_report.png
```

## Run the API

From the project root:

```bash
uvicorn school_feedback.api:app --reload
```

![Interactive API](./screenshots/inter_api_sfa.jpg)

Open the interactive API page at `http://127.0.0.1:8000/docs`.

### API endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/health` | Check that the API is running |
| POST | `/feedback/upload` | Upload a CSV file |
| GET | `/analysis/summary` | Return quality metrics and theme counts |
| GET | `/reports/visual` | Return a PNG chart |

Health Page:

![Health Page](./screenshots/health_sfa.jpg)

Analysis Summary Page:
![Analysis Summary Page](./screenshots/analysis_summary_sfa.jpg)
Visual Report Page:
![Visual Report Page](./screenshots/visual_report_sfa.jpg)

The CSV must contain a `comment` column. `feedback_id`, `date`, and `rating` are optional.

### Test the API in `/docs`

1. Expand `POST /feedback/upload`.
2. Click **Try it out**.
3. Choose `data/sample_feedback.csv`.
4. Click **Execute**.
5. Run `GET /analysis/summary`.
6. Run `GET /reports/visual` to see the chart response.

The API stores the most recently uploaded dataset in process memory. 

## Run the tests

```bash
py -m pytest -v
```

![Tests](./screenshots/test_sfa.jpg)

For a coverage report, install pytest-cov and run:

```bash
pip install pytest-cov
pytest --cov=school_feedback --cov-report=term-missing
```

![Coverage Report](./screenshots/coverage_report_sfa.jpg)

## CSV format

Minimum:

```csv
comment
"The toilets need cleaning"
"The bus arrives late"
```

Optional columns:

- `feedback_id`: survey response identifier
- `date`: date the feedback was submitted
- `rating`: numeric rating, for example 1 to 5

A sample file with 25 rows is included in `data/sample_feedback.csv`.

## HOW THE ALGORITHM WORKS

1. Normalize each comment.
2. Split it into tokens.
3. Remove common stop words, very short tokens, and numeric-only tokens.
4. Treat blank comments as empty.
5. Treat comments with fewer than two remaining tokens as likely noise.
6. Compare the remaining tokens with each theme's keyword list.
7. Allow multiple themes per comment.
8. Count comments assigned to each theme and calculate the percentage of usable comments.

## INTERPRETATION LIMITS

- A keyword match is a possible topic signal, not proof that the comment is positive or negative.
- A comment can match multiple themes. Therefore, theme percentages may add up to more than 100%.
- The word `late` is currently part of Transport, but context can matter; a keyword system can misclassify unusual sentences.
- Short comments may be meaningful but are flagged as noise by the simple two-token rule.
- Repeated comments are counted and a duplicate count is reported. Repetition may represent many students reporting the same issue, so duplicates are not removed.
- Theme frequency does not establish severity, cause, representativeness, or what action the school should take.
