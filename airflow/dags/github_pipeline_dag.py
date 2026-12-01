
from datetime import timedelta
from pathlib import Path

import pendulum

from airflow.sdk import DAG
from airflow.providers.standard.operators.bash import BashOperator


PROJECT_DIR = Path(__file__).resolve().parents[2]
PYTHON = str(PROJECT_DIR / "venv" / "bin" / "python")


with DAG(
    dag_id="github_repository_pipeline",
    description="Collect, clean and load GitHub repository data",
    start_date=pendulum.datetime(2026, 12, 1, tz="UTC"),
    schedule="0 2 * * *",
    catchup=False,
    max_active_runs=1,
    default_args={
        "owner": "tomiris",
        "retries": 2,
        "retry_delay": timedelta(minutes=5),
    },
    tags=["github", "playwright", "sqlite", "etl"],
) as dag:

    scrape_repositories = BashOperator(
        task_id="scrape_repositories",
        bash_command=f'"{PYTHON}" "{PROJECT_DIR}/src/scraper.py"',
        cwd=str(PROJECT_DIR),
    )

    fetch_repository_details = BashOperator(
        task_id="fetch_repository_details",
        bash_command=f'"{PYTHON}" "{PROJECT_DIR}/src/fetch_repository_details.py"',
        cwd=str(PROJECT_DIR),
    )

    clean_repositories = BashOperator(
        task_id="clean_repositories",
        bash_command=f'"{PYTHON}" "{PROJECT_DIR}/src/cleaner.py"',
        cwd=str(PROJECT_DIR),
    )

    load_to_sqlite = BashOperator(
        task_id="load_to_sqlite",
        bash_command=f'"{PYTHON}" "{PROJECT_DIR}/src/loader.py"',
        cwd=str(PROJECT_DIR),
    )

    (
        scrape_repositories
        >> fetch_repository_details
        >> clean_repositories
        >> load_to_sqlite
    )
