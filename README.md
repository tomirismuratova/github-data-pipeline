# GitHub Repository Data Pipeline

## 1. Project Overview

This project is an automated data pipeline that collects GitHub repository information, cleans the data, and stores it in an SQLite database.

We use GitHub Search as our data source. Playwright opens GitHub search pages and collects repository URLs from dynamically rendered pages. The GitHub REST API is then used to retrieve detailed information about each repository.

Apache Airflow automates the pipeline and runs its tasks in the correct order.

## 2. Technologies Used

- Python
- Playwright
- GitHub REST API
- Pandas
- Requests
- SQLite3
- Apache Airflow

## 3. Project Structure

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
├── README.md
└── requirements.txt
```

## 4. Pipeline Workflow

Our pipeline consists of four main stages:

1. **Scraping:** Playwright collects repository URLs from GitHub search pages.
2. **API Integration:** The GitHub REST API retrieves repository details, including names, owners, descriptions, programming languages, stars, forks, and dates.
3. **Cleaning:** Pandas removes duplicates, handles missing values, normalizes text fields, and converts data types.
4. **Loading:** The cleaned dataset is inserted into an SQLite database.

Apache Airflow automates these stages.

## 5. Data Cleaning

The cleaning process includes:

- Removing duplicate repositories using repository IDs.
- Filling missing descriptions, languages, and licenses.
- Removing unnecessary spaces from text fields.
- Converting date columns to datetime format.
- Converting numeric columns to numeric types.
- Removing records with missing essential values.

The final cleaned dataset is saved as:

`data/processed/github_repositories_cleaned.csv`

## 6. Database Storage

We use SQLite3 to store the cleaned repository data.

**Database file:** `data/output.db`

**Table name:** `repositories`

The table contains 15 columns:

- repository_id — Primary Key
- full_name
- owner
- repository_name
- description
- language
- stars
- forks
- open_issues
- created_at
- updated_at
- size_kb
- default_branch
- license
- repository_url — Unique

The database is created and populated by `src/loader.py`.

### SQL Queries

We also use SQL queries to check and analyze the stored data.

Count all repositories:

```sql
SELECT COUNT(*) FROM repositories;
```

Count repositories by programming language:

```sql
SELECT language, COUNT(*)
FROM repositories
GROUP BY language
ORDER BY COUNT(*) DESC;
```

Find the top 10 repositories by stars:

```sql
SELECT full_name, stars
FROM repositories
ORDER BY stars DESC
LIMIT 10;
```

## 7. Installation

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

Install project dependencies:

```bash
pip install -r requirements.txt
python -m playwright install chromium
```

## 8. GitHub API Configuration

Create a `.env` file in the project root.

You can use the example file:

```bash
cp .env.example .env
```

Add your GitHub token:

```text
GITHUB_TOKEN=your_github_token
```

Never share your personal token or upload the `.env` file.

## 9. Running the Pipeline Manually

Run each stage from the project root:

```bash
python src/scraper.py
```

```bash
python src/fetch_repository_details.py
```

```bash
python src/cleaner.py
```

```bash
python src/loader.py
```

Each script performs one stage of the pipeline.

## 10. Running Apache Airflow

We use Apache Airflow 3.4.0 to schedule and automate the pipeline.

Install Airflow:

```bash
pip install "apache-airflow==3.4.0" --constraint "https://raw.githubusercontent.com/apache/airflow/constraints-3.4.0/constraints-3.14.txt"
```

Set the Airflow home directory:

```bash
export AIRFLOW_HOME="$PWD/airflow"
```

Initialize the Airflow database:

```bash
airflow db migrate
```

Start the Airflow services in three separate terminal windows.

**Terminal 1 — DAG Processor:**

```bash
cd ~/Documents/github-data-pipeline
source venv/bin/activate
export AIRFLOW_HOME="$PWD/airflow"
airflow dag-processor
```

**Terminal 2 — Scheduler:**

```bash
cd ~/Documents/github-data-pipeline
source venv/bin/activate
export AIRFLOW_HOME="$PWD/airflow"
airflow scheduler
```

**Terminal 3 — API Server:**

```bash
cd ~/Documents/github-data-pipeline
source venv/bin/activate
export AIRFLOW_HOME="$PWD/airflow"
airflow api-server
```

Open the Airflow web interface:

`http://localhost:8080`

Find the DAG:

`github_repository_pipeline`

The DAG can be monitored through the Airflow interface.

## 11. Airflow Configuration

Our DAG is located at:

`airflow/dags/github_pipeline_dag.py`

The DAG contains four tasks:

1. `scrape_repositories`
2. `fetch_repository_details`
3. `clean_repositories`
4. `load_to_sqlite`

The tasks run in this order:

**Scraping → API Integration → Cleaning → SQLite Loading**

Configuration:

- Schedule: `0 2 * * *` (once per day at 02:00 UTC).
- Retries: 2.
- Retry delay: 5 minutes.
- Catchup: Disabled.
- Maximum active runs: 1.

Airflow logs are used to monitor task execution and errors.

## 12. Expected Output and Results

During our successful scheduled Airflow run, the pipeline processed 250 unique repositories.

The results were:

- 250 repositories collected.
- 250 repository details successfully retrieved.
- 250 records processed by the cleaning stage.
- 250 records inserted into SQLite.
- 15 columns in the final dataset.
- All four Airflow tasks completed successfully.

The final database is:

`data/output.db`

The cleaned dataset is:

`data/processed/github_repositories_cleaned.csv`

The successful execution is confirmed by the Airflow task logs.

## 13. Screenshots

The `screenshots/` folder contains evidence of the project execution, including:

- GitHub dynamic search and scraping.
- GitHub API connection and data collection.
- Cleaned dataset.
- SQLite database.
- SQL query results.
- Airflow DAG with successful tasks.
- Airflow DAG run history.
- Individual Airflow task logs.
- Installed project dependencies.

## 14. Conclusion

This project demonstrates a complete data pipeline from a dynamic website to a database.

We used Playwright for data collection, the GitHub REST API for additional repository information, Pandas for data cleaning, SQLite for storage, and Apache Airflow for automation.

The successful scheduled execution processed 250 repositories and completed all pipeline stages.