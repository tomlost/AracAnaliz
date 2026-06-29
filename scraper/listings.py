from urllib.parse import urljoin


BASE_URL = "https://www.sahibinden.com"


class ListingReader:
    """
    Liste sayfasındaki ilanları okur.
    """

    def __init__(self, page):
        self.page = page

    def read(self):

        listings = []

        rows = self.page.locator("tr.searchResultsItem")

        print(f"\nBulunan ilan : {rows.count()}\n")

        for i in range(rows.count()):

            row = rows.nth(i)

            try:

                title = row.locator("a.classifiedTitle").inner_text().strip()

                href = row.locator("a.classifiedTitle").get_attribute("href")

                price = row.locator("td.searchResultsPriceValue").inner_text().strip()

                listings.append(
                    {
                        "title": title,
                        "price": price,
                        "url": urljoin(BASE_URL, href),
                    }
                )

            except Exception as e:

                print(f"Hata ({i}) : {e}")

        return listings