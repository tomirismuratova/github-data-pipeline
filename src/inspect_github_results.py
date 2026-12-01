
import re
from playwright.sync_api import sync_playwright


EXCLUDED_PATHS = {
    "search", "topics", "contact", "login", "signup",
    "features", "settings", "orgs", "users", "sponsors",
    "marketplace", "collections", "enterprise", "about",
    "site", "notifications", "issues", "pulls",
    "discussions", "actions", "security", "codespaces"
}


def main():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page(
            viewport={"width": 1440, "height": 1000}
        )

        url = "https://github.com/search?q=python&type=repositories"

        print("Opening GitHub Search...")

        page.goto(
            url,
            wait_until="domcontentloaded",
            timeout=60000
        )

        page.wait_for_timeout(5000)

        print("Page title:", page.title())
        print("Current URL:", page.url)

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

        print("\nValid repositories found:", len(repositories))

        print("\nFirst 10 repositories:")

        for repository in repositories[:10]:
            print("https://github.com/" + repository)

        print("\nSearch result information:")

        print(
            "Results list found:",
            page.locator('[data-testid="results-list"]').count()
        )

        print(
            "Next page link found:",
            page.locator('a[aria-label*="Next"]').count()
        )

        print("Page URL:", page.url)

        browser.close()


if __name__ == "__main__":
    main()
