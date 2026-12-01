
import re
import time
import pandas as pd
from playwright.sync_api import sync_playwright


SEARCH_QUERIES = [
    "python",
    "javascript",
    "react",
    "machine-learning",
    "data-science"
]

TARGET_COUNT = 250

EXCLUDED_PATHS = {
    "search", "topics", "contact", "login", "signup",
    "features", "settings", "orgs", "users", "sponsors",
    "marketplace", "collections", "enterprise", "about",
    "site", "notifications", "issues", "pulls",
    "discussions", "actions", "security", "codespaces"
}


def extract_repositories(page):
    links = page.locator('a[href^="/"]').all()
    repositories = []

    for link in links:
        href = link.get_attribute("href")

        if not href:
            continue

        path = href.split("?")[0].strip("/")

        if not re.fullmatch(r"[^/]+/[^/]+", path):
            continue

        owner, repo = path.split("/")

        if owner.lower() in EXCLUDED_PATHS:
            continue

        if path not in repositories:
            repositories.append(path)

    return repositories


def main():
    all_repositories = set()

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page(
            viewport={"width": 1440, "height": 1000}
        )

        for query in SEARCH_QUERIES:
            print(f"\nSearching: {query}")

            for page_number in range(1, 11):
                if len(all_repositories) >= TARGET_COUNT:
                    break

                url = (
                    "https://github.com/search"
                    f"?q={query}&type=repositories&p={page_number}"
                )

                print(f"Opening page {page_number}: {url}")

                try:
                    page.goto(
                        url,
                        wait_until="domcontentloaded",
                        timeout=60000
                    )

                    page.wait_for_timeout(3000)

                    repositories = extract_repositories(page)

                    new_count = 0

                    for repository in repositories:
                        if repository not in all_repositories:
                            all_repositories.add(repository)
                            new_count += 1

                    print(
                        f"Found: {len(repositories)}, "
                        f"New: {new_count}, "
                        f"Total: {len(all_repositories)}"
                    )

                    if not repositories:
                        print("No repositories found. Moving to next query.")
                        break

                    time.sleep(2)

                except Exception as error:
                    print(f"Error: {error}")
                    break

            if len(all_repositories) >= TARGET_COUNT:
                break

        browser.close()

    data = [
        {
            "repository_url": f"https://github.com/{repository}",
            "owner": repository.split("/")[0],
            "repository_name": repository.split("/")[1]
        }
        for repository in sorted(all_repositories)
    ]

    df = pd.DataFrame(data)

    df.to_csv(
        "data/raw/github_repositories.csv",
        index=False
    )

    print("\nCollection completed!")
    print("Total unique repositories:", len(df))
    print("Saved to: data/raw/github_repositories.csv")


if __name__ == "__main__":
    main()
