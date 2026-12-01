# GitHub Repository Data Pipeline

## Project Overview

This project is an automated data pipeline that collects GitHub repository information, cleans the data, and stores it in an SQLite database.

The project uses Playwright to collect repository links from GitHub search pages and the GitHub REST API to retrieve additional repository information.

Apache Airflow is used to automate and schedule the pipeline.

## Technologies

- Python
- Playwright
- GitHub REST API
- Pandas
- Apache Airflow
- SQLite
- Requests

## Project Structure

```text
github-data-pipeline/
├── airflow/
│   └── dags/
│       └── github_pipeline_dag.py
├── data/
│   ├── raw/
│   ├── processed/
│   └── output.db
├── screenshots/
├── src/
│   ├── scraper.py
│   ├── fetch_repository_details.py
│   ├── cleaner.py
│   ├── loader.py
│   ├── test_github_api.py
│   └── test_playwright.py
├── .env.example
├── .gitignore
└── requirements.txt
```

## Pipeline Workflow

1. **Data Collection:** Playwright collects repository URLs from GitHub search pages.
2. **API Integration:** The GitHub REST API retrieves repository details such as stars, forks, programming language, description, and creation date.
3. **Data Cleaning:** Pandas removes duplicates, handles missing values, normalizes text, and converts data types.
4. **Data Loading:** Cleaned records are stored in an SQLite database.
5. **Automation:** Apache Airflow runs the tasks in the correct order.

## Database

The final database is stored in:

`data/output.db`

The database contains a table named `repositories`.

## Installation

Clone the repository:

```bash
git clone https://github.com/tomirismuratova/github-data-pipeline.git
cd github-data-pipeline
```

Create and activate a virtual environment:

```bash
python -m venv venv
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
python -m playwright install chromium
```

## GitHub API Configuration

Create a `.env` file in the project root and add your GitHub token:

```text
GITHUB_TOKEN=your_github_token
```

Never share your personal token or upload the `.env` file.

## Running the Pipeline

Run the pipeline steps individually:

```bash
python src/scraper.py
python src/fetch_repository_details.py
python src/cleaner.py
python src/loader.py
```

Airflow DAG:

`airflow/dags/github_pipeline_dag.py`

The DAG is scheduled to run once per day.

