import pytest

from playwright.sync_api import sync_playwright


BASE_URL = "http://127.0.0.1:5001/"


@pytest.mark.parametrize(
    "scenario",
    ["delay_12", "http_500", "temporary_unavailability"]
)
def test_server_delay_additional(scenario):
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        page.set_default_timeout(25000)

        try:
            page.goto(BASE_URL)

            if scenario == "delay_12":
                page.locator("#delay_seconds").evaluate(
                    "(element) => element.value = '12'"
                )

            elif scenario == "http_500":
                page.locator("#resilience_mode").evaluate(
                    "(element) => element.value = 'http_500'"
                )

            elif scenario == "temporary_unavailability":
                page.locator("#resilience_mode").evaluate(
                    "(element) => element.value = 'temporary_unavailability'"
                )
                page.locator("#attempt").evaluate(
                    "(element) => element.value = '1'"
                )

            page.locator("#username").fill("testuser")
            page.locator("#password").fill("12345")
            page.locator("button[type='submit']").click()

            if scenario == "delay_12":
                dashboard = page.locator("#dashboard")
                dashboard.wait_for(state="visible", timeout=25000)
                assert dashboard.inner_text() == "Hoş geldiniz!"

            elif scenario == "http_500":
                page.locator("body").get_by_text(
                    "Internal Server Error"
                ).wait_for(state="visible", timeout=10000)

            elif scenario == "temporary_unavailability":
                page.locator("body").get_by_text(
                    "Service Temporarily Unavailable"
                ).wait_for(state="visible", timeout=10000)

                # Kontrollü ikinci deneme
                page.goto(BASE_URL)

                page.locator("#resilience_mode").evaluate(
                    "(element) => element.value = 'temporary_unavailability'"
                )
                page.locator("#attempt").evaluate(
                    "(element) => element.value = '2'"
                )

                page.locator("#username").fill("testuser")
                page.locator("#password").fill("12345")
                page.locator("button[type='submit']").click()

                dashboard = page.locator("#dashboard")
                dashboard.wait_for(state="visible", timeout=10000)
                assert dashboard.inner_text() == "Hoş geldiniz!"

            print(f"\nPlaywright - {scenario}: Test başarılı")

        finally:
            browser.close()
