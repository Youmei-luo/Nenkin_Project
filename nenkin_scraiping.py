SKIP_EXT = [".pdf", ".xls", ".xlsx", ".doc", ".docx", ".zip", ".jpg", ".png"]
from playwright.sync_api import sync_playwright
import time

BASE = "https://www.nenkin.go.jp/"
KEYWORDS = ["海外", "転入", "帰国", "住民票", "第1号", "国民年金"]

visited = set()

def extract_text(page, url):
    texts = []
    elements = page.query_selector_all("p, li")

    for el in elements:
        text = el.inner_text().strip()
        if any(k in text for k in KEYWORDS):
            texts.append(text)

    return texts


def crawl(depth=2):
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        to_visit = [BASE]

        with open("nenkin_result.txt", "w", encoding="utf-8") as f:

            for d in range(depth):
                print(f"\n=== DEPTH {d+1} ===")
                next_round = []

                for url in to_visit:
                    if url in visited:
                        continue

                    visited.add(url)

                    print("CHECK:", url)

                    # ファイルを除外
                    if any(url.lower().endswith(ext) for ext in SKIP_EXT):
                        print("  -> SKIP FILE")
                        continue

                    page.goto(url, timeout=60000)


                    texts = extract_text(page, url)

                    if texts:
                        print("  -> TEXT FOUND")
                        f.write("\n=== " + url + " ===\n")
                        for t in texts:
                            f.write(t + "\n")

                    from urllib.parse import urljoin
                    links = page.query_selector_all("a")
                    for a in links:
                        href = a.get_attribute("href")
                        if href:
                            full_url = urljoin(url, href)
                            if full_url.startswith("https://www.nenkin.go.jp"):
                                next_round.append(full_url)


                    time.sleep(1)

                to_visit = list(set(next_round))

        browser.close()


if __name__ == "__main__":
    crawl(depth=3)
