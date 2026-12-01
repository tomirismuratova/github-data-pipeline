import os
import time
import requests
import pandas as pd

from dotenv import load_dotenv


load_dotenv()

TOKEN = os.getenv("GITHUB_TOKEN")

INPUT_FILE = "data/raw/github_repositories.csv"
OUTPUT_FILE = "data/raw/github_repository_details.csv"

HEADERS = {
    "Authorization": f"Bearer {TOKEN}",
    "Accept": "application/vnd.github+json",
    "X-GitHub-Api-Version": "2022-11-28"
}


def main():
    if not TOKEN:
        raise ValueError("GitHub token was not found in .env")

    print("Loading repository links...")

    repositories_df = pd.read_csv(INPUT_FILE)

    session = requests.Session()
    session.headers.update(HEADERS)

    repository_data = []
    failed = 0

    total = len(repositories_df)

    print(f"Repositories to process: {total}")

    for index, row in repositories_df.iterrows():
        owner = row["owner"]
        repository = row["repository_name"]

        url = f"https://api.github.com/repos/{owner}/{repository}"

        try:
            response = session.get(url, timeout=30)

            if response.status_code == 200:
                data = response.json()

                repository_data.append({
                    "repository_id": data.get("id"),
                    "full_name": data.get("full_name"),
                    "owner": data.get("owner", {}).get("login"),
                    "repository_name": data.get("name"),
                    "description": data.get("description"),
                    "language": data.get("language"),
                    "stars": data.get("stargazers_count"),
                    "forks": data.get("forks_count"),
                    "open_issues": data.get("open_issues_count"),
                    "created_at": data.get("created_at"),
                    "updated_at": data.get("updated_at"),
                    "size_kb": data.get("size"),
                    "default_branch": data.get("default_branch"),
                    "license": (
                        data.get("license", {}).get("name")
                        if data.get("license")
                        else None
                    ),
                    "repository_url": data.get("html_url")
                })

            elif response.status_code == 404:
                failed += 1
                print(f"{index + 1}/{total}: Repository not found: {owner}/{repository}")

            elif response.status_code == 403:
                print("GitHub API access limit or permission error.")
                print("Response:", response.text[:300])
                break

            else:
                failed += 1
                print(
                    f"{index + 1}/{total}: "
                    f"Error {response.status_code}: {owner}/{repository}"
                )

        except requests.RequestException as error:
            failed += 1
            print(f"Request failed for {owner}/{repository}: {error}")

        if (index + 1) % 25 == 0:
            print(
                f"Progress: {index + 1}/{total} | "
                f"Successfully collected: {len(repository_data)}"
            )

        time.sleep(0.2)

    if repository_data:
        details_df = pd.DataFrame(repository_data)

        details_df.to_csv(
            OUTPUT_FILE,
            index=False
        )

        print("\nCollection completed!")
        print("Successful repositories:", len(details_df))
        print("Failed repositories:", failed)
        print("Saved to:", OUTPUT_FILE)
        print("\nColumns:", list(details_df.columns))
        print("\nFirst 5 records:")
        print(details_df.head())

    else:
        print("No repository details were collected.")


if __name__ == "__main__":
    main()
