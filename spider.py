import asyncio
import csv

from playwright.async_api import async_playwright

url = "https://toscrape.com"


async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=False)
        page = await browser.new_page()
        await page.goto(url)
        # Go to the second page of the website
        await page.get_by_role("link").nth(2).click()
        # Wait for the page to load and the articles to be present
        await page.wait_for_load_state("domcontentloaded")
        await page.wait_for_selector("article")
        # Get the number of articles on the page
        qty = await page.get_by_role("article").count()
        # Print the titles of the articles
        if qty == 0:
            print("No articles found.")
        else:
            with open("llibres.csv", "w", newline="", encoding="utf-8") as file:
                writer = csv.writer(file)
                writer.writerow(["Title", "Price"])
                for i in range(qty):
                    title = (
                        await page.get_by_role("article")
                        .nth(i)
                        .locator("a")
                        .nth(1)
                        .get_attribute("title")
                    )
                    price = (
                        await page.get_by_role("article")
                        .nth(i)
                        .locator(".price_color")
                        .nth(0)
                        .inner_text()
                    )
                    writer.writerow([title, price])
        await browser.close()


if __name__ == "__main__":
    asyncio.run(main())
