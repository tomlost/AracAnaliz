from database.database import Database
from scraper.browser import Browser
from scraper.detail_reader import DetailReader
from scraper.listing_reader import ListingReader
from scraper.paginator import Paginator


class Crawler:
    """Arama sonuç sayfalarını dolaşır ve ilan detaylarını okuyarak veritabanına kaydeder."""

    def __init__(self):

        self.browser = Browser()

        self.main_page = self.browser.main_page

        self.database = Database()

    def run(self):

        paginator = Paginator(self.main_page)

        listing_reader = ListingReader(self.main_page)

        pages = paginator.get_pages()

        print(f"\nToplam {len(pages)} sayfa bulundu.\n")

        total_read = 0
        total_saved_before = self.database.count()

        #
        # İlk sayfa
        #

        total_read += self._process_current_page(
            listing_reader,
            page_number=1,
        )

        #
        # Sonraki sayfalar
        #

        for page_info in pages:

            if page_info["page"] == 1:
                continue

            print(f"\nSayfa {page_info['page']} okunuyor...")

            self.main_page.goto(page_info["url"])

            self.main_page.wait_for_selector("tr.searchResultsItem")

            total_read += self._process_current_page(
                listing_reader,
                page_number=page_info["page"],
            )

        total_saved_after = self.database.count()

        print("\n" + "=" * 70)
        print(f"OKUNAN İLAN           : {total_read}")
        print(f"YENİ EKLENEN İLAN     : {total_saved_after - total_saved_before}")
        print(f"VERİTABANINDA TOPLAM  : {total_saved_after}")
        print("=" * 70)

        self.database.close()
        self.browser.close()

    def _process_current_page(
        self,
        listing_reader,
        page_number,
    ):

        listings = listing_reader.read()

        print(f"Sayfa {page_number} : {len(listings)} ilan bulundu")

        completed = []

        for index, listing in enumerate(listings, start=1):

            if not listing.url:
                completed.append(listing)
                continue

            print(
                f"   [{index}/{len(listings)}] okunuyor...",
                end="\r",
                flush=True,
            )

            detail_page = self.browser.new_page()

            try:

                detail_page.goto(listing.url)

                detail_page.wait_for_load_state("domcontentloaded")

                detail_reader = DetailReader(detail_page)

                detail_reader.read(listing)

            except Exception as ex:

                print(f"\nDetay okunamadı : {listing.url}")
                print(ex)

            finally:

                self.browser.close_page(detail_page)

            completed.append(listing)

        print(" " * 80, end="\r")
        print(f"Sayfa {page_number} : {len(completed)} ilan işlendi")

        self.database.save_listings(completed)

        return len(completed)