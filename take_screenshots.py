import asyncio
from playwright.async_api import async_playwright
import os

BASE_URL = "http://localhost:8080"
SCREENSHOT_DIR = "screenshots"

# Pages to screenshot
PAGES = [
    ("index.html", "homepage"),
    ("contact.html", "contact"),
    ("services.html", "services"),
    ("about.html", "about"),
    ("areas.html", "areas"),
    ("fit.html", "fit"),
    ("credit-repair-boston-ma.html", "boston"),
    ("credit-repair-quincy-ma.html", "quincy"),
    ("credit-repair-brockton-ma.html", "brockton"),
]

# Viewport sizes: mobile (360, 390, 430) and desktop
VIEWPORTS = [
    (360, 800, "mobile-360"),
    (390, 844, "mobile-390"),
    (430, 932, "mobile-430"),
    (1440, 900, "desktop"),
]

async def main():
    os.makedirs(SCREENSHOT_DIR, exist_ok=True)

    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)

        for page_path, page_name in PAGES:
            url = f"{BASE_URL}/{page_path}"
            print(f"Processing {page_name} ({url})...")

            for width, height, vp_name in VIEWPORTS:
                page = await browser.new_page(viewport={"width": width, "height": height})

                try:
                    await page.goto(url, wait_until="networkidle", timeout=30000)
                    # Wait for any lazy-loaded content and animations
                    await page.wait_for_timeout(1000)

                    # Scroll to bottom and back to trigger any scroll animations
                    await page.evaluate("window.scrollTo(0, document.body.scrollHeight)")
                    await page.wait_for_timeout(500)
                    await page.evaluate("window.scrollTo(0, 0)")
                    await page.wait_for_timeout(500)

                    screenshot_path = f"{SCREENSHOT_DIR}/{page_name}-{vp_name}.png"
                    await page.screenshot(path=screenshot_path, full_page=True)
                    print(f"  ✓ {vp_name} -> {screenshot_path}")
                except Exception as e:
                    print(f"  ✗ {vp_name} failed: {e}")
                finally:
                    await page.close()

        await browser.close()

    print(f"\nAll screenshots saved to {SCREENSHOT_DIR}/")

if __name__ == "__main__":
    asyncio.run(main())