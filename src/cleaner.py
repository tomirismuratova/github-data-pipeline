
import pandas as pd


INPUT_FILE = "data/raw/github_repository_details.csv"
OUTPUT_FILE = "data/processed/github_repositories_cleaned.csv"


def main():
    print("Loading raw repository data...")

    df = pd.read_csv(INPUT_FILE)

    initial_rows = len(df)

    print("Initial rows:", initial_rows)

    # Remove duplicate repositories
    df = df.drop_duplicates(subset=["repository_id"])

    # Remove extra spaces from text columns
    text_columns = [
        "full_name",
        "owner",
        "repository_name",
        "description",
        "language",
        "default_branch",
        "license",
        "repository_url"
    ]

    for column in text_columns:
        df[column] = df[column].apply(
            lambda value: value.strip()
            if isinstance(value, str)
            else value
        )

    # Replace missing text values
    df["description"] = df["description"].fillna("No description")
    df["language"] = df["language"].fillna("Not specified")
    df["license"] = df["license"].fillna("Not specified")

    # Convert dates to datetime format
    df["created_at"] = pd.to_datetime(
        df["created_at"],
        errors="coerce",
        utc=True
    )

    df["updated_at"] = pd.to_datetime(
        df["updated_at"],
        errors="coerce",
        utc=True
    )

    # Convert numeric columns
    numeric_columns = [
        "repository_id",
        "stars",
        "forks",
        "open_issues",
        "size_kb"
    ]

    for column in numeric_columns:
        df[column] = pd.to_numeric(
            df[column],
            errors="coerce"
        )

    # Remove records with missing essential values
    df = df.dropna(
        subset=[
            "repository_id",
            "full_name",
            "owner",
            "repository_name",
            "created_at",
            "updated_at",
            "repository_url"
        ]
    )

    # Save cleaned dataset
    df.to_csv(
        OUTPUT_FILE,
        index=False
    )

    print("\nCleaning completed!")
    print("Initial rows:", initial_rows)
    print("Final rows:", len(df))
    print("Removed rows:", initial_rows - len(df))
    print("Duplicates:", df.duplicated(subset=["repository_id"]).sum())

    print("\nMissing values after cleaning:")
    print(df.isna().sum())

    print("\nData types:")
    print(df.dtypes)

    print("\nCleaned dataset saved to:", OUTPUT_FILE)


if __name__ == "__main__":
    main()
