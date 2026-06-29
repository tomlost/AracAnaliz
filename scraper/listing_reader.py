from urllib.parse import urljoin

from models.listing import Listing
from scraper.parser import parse_price
from scraper.selectors import (
    LISTING_ROW,
    PRICE,
    TITLE,
)

BASE_URL = "https://www.sahibinden.com"


class ListingReader:
    """Arama sonuç sayfasındaki ilanları okur."""

    def __init__(self, page):
        self.page = page

    @staticmethod
    def _extract_listing_id(url: str) -> str | None:
        """
        https://www.sahibinden.com/ilan/...-1325036561/detay

        ->
        1325036561
        """

        parts = url.rstrip("/").split("/")

        for part in reversed(parts):
            if part.isdigit():
                return part

        return None

    def read(self) -> list[Listing]:

        listings: list[Listing] = []

        rows = self.page.locator(LISTING_ROW)

        count = rows.count()

        print(f"\nBulunan ilan : {count}\n")

        for i in range(count):

            row = rows.nth(i)

            try:

                title = row.locator(TITLE).inner_text().strip()

                href = row.locator(TITLE).get_attribute("href")

                if not href:
                    continue

                url = urljoin(BASE_URL, href)

                price_text = row.locator(PRICE).inner_text().strip()

                listing = Listing(
                    listing_id=self._extract_listing_id(url),
                    title=title,
                    price=parse_price(price_text),
                    url=url,
                )

                listings.append(listing)

            except Exception as e:

                print(f"[{i}] okunamadı : {e}")

        return listings