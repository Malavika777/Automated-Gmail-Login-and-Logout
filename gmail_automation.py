from playwright.sync_api import sync_playwright

def run():
    with sync_playwright() as p:
        # Try Firefox instead of Chromium
        browser = p.firefox.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()

        page.goto("https://mail.google.com/")

        page.fill('input[type="email"]', 'srinisagapriya@gmail.com')
        page.click('button:has-text("Next")')
        page.wait_for_timeout(2000)

        page.fill('input[type="password"]', 'punith74')
        page.click('button:has-text("Next")')
        page.wait_for_navigation()

        try:
            page.wait_for_selector('div[role="main"]', timeout=15000)
            print("Login successful!")
        except:
            print("Login failed or blocked by Google.")

        # Logout (selectors may need adjustment)
        try:
            page.click('a[aria-label^="Google Account"]')
            page.click('a[href*="Logout"]')
            print("Logged out.")
        except:
            print("Logout failed or selectors not found.")

        browser.close()

if __name__ == "__main__":
    run()