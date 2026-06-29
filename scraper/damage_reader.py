from __future__ import annotations

import re

from playwright.sync_api import Page

from models.listing import Listing
from scraper.parser import normalize_whitespace, parse_int


class DamageReader:
    """Hasar, Tramer, boya ve değişen bilgilerini okur."""

    def read(self, page: Page, listing: Listing) -> Listing:

        text = self._get_page_text(page)

        self._read_damage_record(text, listing)
        self._read_tramer(text, listing)
        self._read_paint(text, listing)
        self._read_changed(text, listing)

        return listing

    def _get_page_text(self, page: Page) -> str:

        try:

            body = page.locator("body")

            if body.count():

                return normalize_whitespace(body.first.inner_text())

        except Exception:
            pass

        return ""

    def _read_damage_record(
        self,
        text: str,
        listing: Listing,
    ) -> None:

        m = re.search(
            r"Hasar Kaydı\s*:?\s*(.+?)(?:\n|$)",
            text,
            flags=re.IGNORECASE,
        )

        if m:

            listing.damage_record = normalize_whitespace(
                m.group(1)
            )

    def _read_tramer(
        self,
        text: str,
        listing: Listing,
    ) -> None:

        m = re.search(
            r"Tramer\s*:?\s*([\d\., ]+)",
            text,
            flags=re.IGNORECASE,
        )

        if not m:
            return

        listing.tramer = parse_int(m.group(1))

    def _read_paint(
        self,
        text: str,
        listing: Listing,
    ) -> None:

        m = re.search(
            r"Boyalı\s*Parça\s*:?\s*(\d+)",
            text,
            flags=re.IGNORECASE,
        )

        if m:

            listing.paint_count = int(m.group(1))

    def _read_changed(
        self,
        text: str,
        listing: Listing,
    ) -> None:

        m = re.search(
            r"Değişen\s*Parça\s*:?\s*(\d+)",
            text,
            flags=re.IGNORECASE,
        )

        if m:

            listing.changed_count = int(m.group(1))