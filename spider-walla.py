import asyncio
import csv

from playwright.async_api import async_playwright

url = "https://es.wallapop.com"
search_term = "super nintendo turtles in time"


async def scrape_page(page):
    # Wait for the page to load and the articles to be present
    await page.wait_for_load_state("domcontentloaded")
    await page.wait_for_selector('div[class^="item-card_ItemCard--vertical__"]')
    qty = await page.locator('div[class^="item-card_ItemCard--vertical__"]').count()

    if qty == 0:
        print("No items found.")
    else:
        with open("walla-items.csv", "w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(["Title", "Price", "Link"])
            # Scrolling through the page to load more items
            # and save them to the CSV file
            while True:
                for i in range(qty):
                    title = (
                        await page.locator(
                            'div[class^="item-card_ItemCard--vertical__"]'
                        )
                        .nth(i)
                        .locator("a")
                        .nth(0)
                        .get_attribute("title")
                    )
                    price = (
                        await page.locator(
                            'div[class^="item-card_ItemCard--vertical__"]'
                        )
                        .nth(i)
                        .locator("strong")
                        .nth(0)
                        .inner_text()
                    )
                    link = f"https://es.wallapop.com{
                        await page.locator(
                            'div[class^="item-card_ItemCard--vertical__"]'
                        )
                        .nth(i)
                        .locator('a')
                        .nth(0)
                        .get_attribute('href')
                    }"
                    writer.writerow([title, price, link])
                # Scroll down to load more items
                await page.evaluate("window.scrollBy(0, window.innerHeight)")
                await asyncio.sleep(2)  # Wait for new items to load
                new_qty = await page.locator(
                    'div[class^="item-card_ItemCard--vertical__"]'
                ).count()
                if new_qty == qty:
                    break  # No new items loaded, exit the loop
                qty = new_qty
            # for i in range(qty):
            #     title = (
            #         await page.locator('div[class^="item-card_ItemCard--vertical__"]')
            #         .nth(i)
            #         .locator("a")
            #         .nth(0)
            #         .get_attribute("title")
            #     )
            #     price = (
            #         await page.locator('div[class^="item-card_ItemCard--vertical__"]')
            #         .nth(i)
            #         .locator("strong")
            #         .nth(0)
            #         .inner_text()
            #     )
            #     link = f"https://es.wallapop.com{await page
            #         .locator('div[class^="item-card_ItemCard--vertical__"]')
            #         .nth(i)
            #         .locator("a")
            #         .nth(0)
            #         .get_attribute("href")}"
            #     print(f"Title: {title}, Price: {price}, Link: {link}")


async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=False)
        page = await browser.new_page()
        await page.goto(url)
        await page.wait_for_load_state("domcontentloaded")

        # Accept cookies if the button is present
        accept_cookies_button = page.locator(".cmpboxbtn.cmpboxbtnyes.cmptxt_btn_yes")
        if await accept_cookies_button.is_visible():
            await accept_cookies_button.click()
        # Search for "super nintendo" in the search box
        search_box = page.locator("#searchbox-form-input")
        await search_box.fill(search_term)
        await search_box.press("Enter")
        # Wait for the search results to load
        await scrape_page(page)
        # await page.get_by_test_id("scrolling-container")
        #           .evaluate("e => e.scrollTop += 100")
        # Pause to allow the user to see the results
        await asyncio.sleep(10)
        await browser.close()


if __name__ == "__main__":
    asyncio.run(main())
