from playwright.sync_api import sync_playwright

def main():
    with sync_playwright() as p:

        browser = p.chromium.launch(
            channel="chrome",
            headless=False,
            slow_mo=300
        )

        page = browser.new_page()

        print("Opening Stripe Jobs...")

        page.goto(
            "https://stripe.com/jobs/search",
            wait_until="domcontentloaded"
        )

        # Search for Engineer
        search_box = page.get_by_role(
            "textbox",
            name="Search for a job"
        )

        search_box.wait_for()

        search_box.fill("Engineer")

        search_box.press("Enter")

        print("Search completed.")

        page.wait_for_load_state("networkidle")

        # Open Android Engineer job
        job = page.get_by_role(
            "link",
            name="Android Engineer, Terminal",
            exact=True
        )

        job.wait_for()

        job.click()

        page.wait_for_load_state("networkidle")

        print("\n==============================")
        print("Job page opened successfully!")
        print("==============================")
        print("Page Title :", page.title())
        print("Current URL:", page.url)
        print("==============================")

        input("\nPress ENTER to close the browser...")

        browser.close()


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print("\nERROR:")
        print(e)
        input("\nPress ENTER to exit...")