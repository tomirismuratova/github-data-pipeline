from playwright.sync_api import sync_playwright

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

        page.screenshot(
            path="screenshots/05_github_search.png",
            full_page=True
        )

        print("Screenshot saved successfully!")

        browser.close()


if __name__ == "__main__":
    main()
