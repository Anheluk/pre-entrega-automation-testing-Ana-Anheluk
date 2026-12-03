import os
from datetime import datetime

import pytest
import tempfile
from pytest_html import extras
from selenium import webdriver


@pytest.fixture
def driver(request):
    options = webdriver.ChromeOptions()
    options.add_argument("--incognito")
    options.add_argument(f"--user-data-dir={tempfile.mkdtemp()}")
    options.add_argument("--no-first-run")
    options.add_argument("--no-default-browser-check")
    options.add_argument("--password-store=basic")
    options.add_argument("--disable-features=PasswordLeakDetection,SafeBrowsingEnhancedProtection")
    options.add_experimental_option("prefs", {
        "credentials_enable_service": False,
        "profile.password_manager_enabled": False,
        "profile.password_manager_leak_detection": False,
        "safebrowsing.enabled": False,
    })
    options.add_experimental_option("excludeSwitches", ["enable-automation"])
    if os.getenv("HEADLESS") == "true":
        options.add_argument("--headless=new")
        options.add_argument("--no-sandbox")
        options.add_argument("--window-size=1920,1080")
    driver = webdriver.Chrome(options=options)
    request.node.driver = driver
    yield driver
    driver.quit()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    if report.when == "call" and report.failed:
        driver = getattr(item, "driver", None)
        if driver:
            os.makedirs("reports/screenshots", exist_ok=True)
            fecha = datetime.now().strftime("%Y%m%d_%H%M%S")
            nombre = f"{item.name}_{fecha}.png"
            driver.save_screenshot(os.path.join("reports", "screenshots", nombre))

            # Adjunta la captura dentro del reporte HTML
            lista = getattr(report, "extras", [])
            lista.append(extras.png(driver.get_screenshot_as_base64()))
            report.extras = lista