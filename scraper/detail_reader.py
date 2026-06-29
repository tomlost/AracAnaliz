from __future__ import annotations

from playwright.sync_api import Page

from models.listing import Listing
from scraper.parser import (
    normalize_whitespace,
    parse_int,
    parse_km,
    parse_year,
)


class DetailReader:
    """İlan detay sayfasını okuyup Listing nesnesini doldurur."""

    def read(self, page: Page, listing: Listing) -> Listing:

        self._read_specs(page, listing)
        self._read_description(page, listing)

        return listing

    def _read_specs(self, page: Page, listing: Listing) -> None:

        rows = page.locator("ul.classifiedInfoList li")

        if rows.count() == 0:
            rows = page.locator("table tr")

        data: dict[str, str] = {}

        for i in range(rows.count()):

            row = rows.nth(i)

            try:

                strong = row.locator("strong")

                if strong.count():

                    key = normalize_whitespace(strong.first.inner_text())

                    value = normalize_whitespace(
                        row.inner_text().replace(
                            strong.first.inner_text(),
                            "",
                            1,
                        )
                    )

                else:

                    tds = row.locator("td")

                    if tds.count() < 2:
                        continue

                    key = normalize_whitespace(
                        tds.nth(0).inner_text()
                    )

                    value = normalize_whitespace(
                        tds.nth(1).inner_text()
                    )

                if key:
                    data[key] = value

            except Exception:
                continue

        listing.brand = data.get("Marka", listing.brand)
        listing.model = data.get("Seri", listing.model)
        listing.package = data.get("Model", listing.package)

        if "Yıl" in data:
            listing.year = parse_year(data["Yıl"])

        if "Kilometre" in data:
            listing.km = parse_km(data["Kilometre"])

        listing.fuel = data.get("Yakıt", listing.fuel)
        listing.transmission = data.get("Vites", listing.transmission)
        listing.traction = data.get("Çekiş", listing.traction)

        listing.engine = data.get("Motor Hacmi", listing.engine)
        listing.engine_power = data.get("Motor Gücü", listing.engine_power)

        listing.city = data.get("İl", listing.city)
        listing.district = data.get("İlçe", listing.district)

        listing.seller = data.get("Kimden", listing.seller)

        if "Hasar Kaydı" in data:
            listing.damage_record = data["Hasar Kaydı"]

        if "Tramer" in data:
            listing.tramer = parse_int(data["Tramer"])

    def _read_description(
        self,
        page: Page,
        listing: Listing,
    ) -> None:

        selectors = (
            "#classifiedDescription",
            ".classifiedDescription",
            "#classifiedDescription div",
        )

        for selector in selectors:

            try:

                locator = page.locator(selector)

                if locator.count() == 0:
                    continue

                text = normalize_whitespace(
                    locator.first.inner_text()
                )

                if text:
                    listing.description = text
                    return

            except Exception:
                continue