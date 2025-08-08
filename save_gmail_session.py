from playwright.sync_api import sync_playwright

def run():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()

        # Go to Gmail login page
        page.goto("https://mail.google.com/")
        print("Please log in manually, then close the browser window.")

        # Wait for user to log in and close the browser manually
        page.wait_for_timeout(60000)  # Wait for 1 minute

        # Save session state
        context.storage_state(path="gmail_session.json")
        browser.close()

if __name__ == "__main__":
    run()