import sqlite3
import pandas as pd


INPUT_FILE = "data/processed/github_repositories_cleaned.csv"
DATABASE_FILE = "data/output.db"


def main():
    print("Loading cleaned data...")

    df = pd.read_csv(INPUT_FILE)

    # Convert dates to SQLite-compatible text
    df["created_at"] = pd.to_datetime(
        df["created_at"], utc=True
    ).dt.strftime("%Y-%m-%d %H:%M:%S")

    df["updated_at"] = pd.to_datetime(
        df["updated_at"], utc=True
    ).dt.strftime("%Y-%m-%d %H:%M:%S")

    connection = sqlite3.connect(DATABASE_FILE)

    cursor = connection.cursor()

    # Create repository table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS repositories (
            repository_id INTEGER PRIMARY KEY,
            full_name TEXT NOT NULL,
            owner TEXT NOT NULL,
            repository_name TEXT NOT NULL,
            description TEXT,
            language TEXT,
            stars INTEGER,
            forks INTEGER,
            open_issues INTEGER,
            created_at TEXT,
            updated_at TEXT,
            size_kb INTEGER,
            default_branch TEXT,
            license TEXT,
            repository_url TEXT NOT NULL UNIQUE
        )
    """)

    # Clear previous records before loading new data
    cursor.execute("DELETE FROM repositories")

    # Insert cleaned records
    records = df.to_dict(orient="records")

    cursor.executemany("""
        INSERT INTO repositories (
            repository_id,
            full_name,
            owner,
            repository_name,
            description,
            language,
            stars,
            forks,
            open_issues,
            created_at,
            updated_at,
            size_kb,
            default_branch,
            license,
            repository_url
        )
        VALUES (
            :repository_id,
            :full_name,
            :owner,
            :repository_name,
            :description,
            :language,
            :stars,
            :forks,
            :open_issues,
            :created_at,
            :updated_at,
            :size_kb,
            :default_branch,
            :license,
            :repository_url
        )
    """, records)

    connection.commit()

    # Verify database
    cursor.execute("SELECT COUNT(*) FROM repositories")
    total = cursor.fetchone()[0]

    cursor.execute("PRAGMA table_info(repositories)")
    columns = cursor.fetchall()

    print("\nDatabase loading completed!")
    print("Database:", DATABASE_FILE)
    print("Records inserted:", total)

    print("\nTable columns:")
    for column in columns:
        print(column[1], "-", column[2])

    connection.close()


if __name__ == "__main__":
    main()
