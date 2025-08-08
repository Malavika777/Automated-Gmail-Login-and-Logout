# Gmail Automation with Playwright

## Prerequisites

- Python 3.8+
- Install dependencies:
  ```
  pip install playwright python-dotenv
  playwright install
  ```

## Setup

1. Create a `.env` file in the project folder:
   ```
   GMAIL_EMAIL=your-email@gmail.com
   GMAIL_PASSWORD=your-password
   ```
   Or leave `GMAIL_PASSWORD` blank to enter it manually at runtime.

2. Run the script:
   ```
   python gmail_automation.py
   ```

## Important

- **Google will likely block automated logins.**  
- This script is for educational purposes only.
- For reliable Gmail automation, use the [Gmail API](https://developers.google.com/gmail/api).