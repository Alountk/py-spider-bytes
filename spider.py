import asyncio

from playwright.async_api import async_playwright

url = "https://toscrape.com"


async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=False)
        page = await browser.new_page()
        await page.goto(url)
        await page.get_by_role("link").nth(2).click()
        await page.wait_for_load_state("domcontentloaded")
        await page.wait_for_selector("article")
        qty = await page.get_by_role("article").count()
        if qty == 0:
            print("No articles found.")
        else:
            for i in range(qty):
                print(
                    await page.get_by_role("article")
                    .nth(i)
                    .locator("a")
                    .nth(1)
                    .get_attribute("title")
                )
        await browser.close()


if __name__ == "__main__":
    asyncio.run(main())
