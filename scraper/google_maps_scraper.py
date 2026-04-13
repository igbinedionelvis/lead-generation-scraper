from playwright.sync_api import sync_playwright
from utils.logger import get_logger
import re

logger = get_logger(__name__)


def scrape_google_maps(query):
    results = []

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        search_url = f"https://www.google.com/maps/search/{query}"
        logger.info(f"Opening: {search_url}")

        page.goto(search_url)
        page.wait_for_timeout(5000)

        previous_count = 0

        # scroll until no new listings load
        while True:
            page.mouse.wheel(0, 3000)
            page.wait_for_timeout(2000)

            cards = page.query_selector_all("div.Nv2PK")
            current_count = len(cards)

            if current_count == previous_count:
                break

            previous_count = current_count

        logger.info(f"Loaded {previous_count} listings")

        links = []

        for card in cards:
            try:
                link = card.query_selector("a").get_attribute("href")
                if link:
                    links.append(link)
            except:
                continue

        logger.info(f"Collected {len(links)} links")

        for link in links:
            try:
                page.goto(link)
                page.wait_for_timeout(3000)

                name = None
                try:
                    name = page.query_selector("h1").inner_text()
                except:
                    pass

                phone = None
                try:
                    phone_el = page.query_selector(
                        "button[data-tooltip='Copy phone number']"
                    )
                    if phone_el:
                        raw_phone = phone_el.get_attribute("aria-label") or ""
                        phone = raw_phone.replace("Phone:", "").strip()
                except:
                    pass

                website = None
                try:
                    website_el = page.query_selector("a[data-tooltip='Open website']")
                    if website_el:
                        website = website_el.get_attribute("href")
                except:
                    pass

                rating = None
                try:
                    content = page.inner_text("body")
                    match = re.search(r"(\d\.\d)\s?★", content)
                    if match:
                        rating = float(match.group(1))
                except:
                    pass

                if name:
                    results.append(
                        {
                            "name": name,
                            "phone": phone,
                            "website": website,
                            "rating": rating,
                            "maps_link": link,
                        }
                    )

                    logger.info(f"Collected: {name}")

            except Exception as e:
                logger.error(f"Error processing link: {e}")
                continue

        browser.close()

    return results
