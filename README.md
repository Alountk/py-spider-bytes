# Scraping Exercise (Python + Playwright)

Asynchronous scraping project using Python and Playwright that navigates the Books to Scrape catalog and exports title and price data to a CSV file.

## Goal

- Navigate from https://toscrape.com to the books section.
- Extract data from each visible book on every page.
- Traverse pagination using the `next` button.
- Save results in `llibres.csv`.

## Project Structure

- `spider.py`: main scraper script.
- `pyproject.toml`: Ruff configuration (lint + auto-fix).
- `.pre-commit-config.yaml`: quality hooks for `ruff check --fix` and `ruff format`.
- `.gitignore`: exclusions for virtual environment, cache, and CSV files.
- `entorn_env/`: local virtual environment.
- `llibres.csv`: scraping output file.

## Scraper Flow

```mermaid
flowchart TD
  A[Start main] --> B[Launch Chromium browser]
  B --> C[Go to toscrape.com]
  C --> D[Click books link]
  D --> E[Wait for DOM and article selector]
    E --> F[scrape_page]
  F --> G[Count articles]
  G --> H{Any articles found?}
  H -- No --> I[Print No articles found]
  H -- Yes --> J[Create or overwrite llibres.csv]
  J --> K[Extract title and price per article]
  K --> L[Write row to CSV]
  L --> M{Is next visible?}
  M -- Yes --> N[Click next and wait for load]
    N --> K
  M -- No --> O[Close browser]
```

## Requirements

- macOS, Linux, or Windows.
- Python 3.10+ (current environment uses Python 3.14).
- Playwright for Python.
- Chromium browser installed by Playwright.

## Installation

### 1) Create and activate a virtual environment (if it does not exist yet)

```bash
python3 -m venv entorn_env
source entorn_env/bin/activate
```

### 2) Install dependencies

```bash
pip install playwright ruff pre-commit
playwright install chromium
```

## Run

With the virtual environment activated:

```bash
python spider.py
```

Expected behavior:

- Chromium opens in visible mode (`headless=False`).
- The books list is traversed across pages.
- `llibres.csv` is generated or overwritten with columns `Title,Price`.

## Output Format

Generated file: `llibres.csv`

Header:

```csv
Title,Price
```

Each row contains:

- `Title`: the book link `title` attribute.
- `Price`: text from `.price_color`.

## Code Quality

This project uses Ruff through pre-commit:

```bash
pre-commit install
pre-commit run --all-files
```

Configured hooks:

- `ruff check --fix`
- `ruff format`

## Relevant Technical Details

- The scraper uses Playwright's asynchronous API (`async_playwright`).
- Before counting or reading articles, it waits for:
  - `page.wait_for_load_state("domcontentloaded")`
  - `page.wait_for_selector("article")`
- This wait avoids counting `0` articles due to race conditions during navigation/debugging.

## Debugging in VS Code

If you see value differences while debugging (for example `qty = 0` on first step and then `20` in the debug console), it is usually caused by rendering timing.

Key points:

- Explicitly wait for `article` before counting.
- Ensure the navigation click has completed.
- Avoid evaluating expressions immediately after click without waiting.

## Common Issues

### 1) Playwright error because browser is not installed

Solution:

```bash
playwright install chromium
```

### 2) Empty or incomplete CSV

Check:

- Whether the `article` selector still exists.
- Whether the target site structure has changed.
- Network connection and loading time.

### 3) Hooks fail on commit

Run locally to inspect/fix:

```bash
pre-commit run --all-files
```

## Suggested Improvements

- Run with `headless=True` for CI automation.
- Add error handling and retry logic for navigation.
- Also store rating, availability, and detail page URL.
- Add integration tests with a limited sample.

## License

Educational use / personal practice.
