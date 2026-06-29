from playwright.sync_api import sync_playwright


def main():

    with sync_playwright() as p:

        browser = p.chromium.connect_over_cdp(
            "http://127.0.0.1:9222"
        )

        context = browser.contexts[0]

        if context.pages:
            page = context.pages[0]
        else:
            page = context.new_page()

        print("=" * 70)
        print(page.title())
        print("=" * 70)

        print("\nSayfalama Linkleri\n")

        links = page.locator("a")

        for i in range(links.count()):

            try:

                text = links.nth(i).inner_text().strip()
                href = links.nth(i).get_attribute("href")

                if text.isdigit():

                    print(f"{text:>3}   {href}")

            except:
                pass

        input("\nEnter...")


if __name__ == "__main__":
    main()