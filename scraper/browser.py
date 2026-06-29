from playwright.sync_api import Page, sync_playwright


class Browser:
    """Playwright tarayıcı yöneticisi."""

    def __init__(self):

        self.playwright = sync_playwright().start()

        self.browser = self.playwright.chromium.connect_over_cdp(
            "http://127.0.0.1:9222"
        )

        if not self.browser.contexts:
            raise RuntimeError("Chrome üzerinde açık bir context bulunamadı.")

        self.context = self.browser.contexts[0]

        if self.context.pages:
            self.main_page = self.context.pages[0]
        else:
            self.main_page = self.context.new_page()

        # Eski kodlarla uyumluluk
        self.page = self.main_page

    def new_page(self) -> Page:
        """Yeni sekme açar."""

        page = self.context.new_page()
        page.set_default_timeout(30000)
        page.set_default_navigation_timeout(30000)

        return page

    def close_page(self, page: Page) -> None:
        """Ana sayfa dışındaki bir sekmeyi kapatır."""

        if page is self.main_page:
            return

        try:
            page.close()
        except Exception:
            pass

    def close(self) -> None:
        """Playwright oturumunu kapatır."""

        try:

            for page in list(self.context.pages):

                if page is self.main_page:
                    continue

                try:
                    page.close()
                except Exception:
                    pass

        finally:
            self.playwright.stop()