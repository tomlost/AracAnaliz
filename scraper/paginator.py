from urllib.parse import urljoin


BASE_URL = "https://www.sahibinden.com"


class Paginator:

    def __init__(self, page):

        self.page = page

    def get_pages(self):

        pages = []

        links = self.page.locator("a")

        for i in range(links.count()):

            try:

                text = links.nth(i).inner_text().strip()
                href = links.nth(i).get_attribute("href")

                if text.isdigit() and href:

                    pages.append({
                        "page": int(text),
                        "url": urljoin(BASE_URL, href)
                    })

            except Exception:
                continue

        # Aynı sayfa numarası tekrar edebiliyor
        unique = {}

        for p in pages:
            unique[p["page"]] = p["url"]

        return [
            {"page": k, "url": v}
            for k, v in sorted(unique.items())
        ]