"""Tarayıcı (Selenium) testleri.

Bu testler çalışan bir uygulama sunucusuna bağlanır. Varsayılan olarak
`pytest` tarafından çalıştırılmaz; `-m browser` ile çalıştırılır.
"""
import os
import unittest

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.common.by import By
from selenium.webdriver.edge.options import Options as EdgeOptions
from selenium.webdriver.edge.service import Service as EdgeService
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


def _build_browser():
    browser_name = os.environ.get("BROWSER", "edge").lower()
    headless = os.environ.get("HEADLESS", "1") != "0"

    if browser_name == "chrome":
        options = ChromeOptions()
        if headless:
            options.add_argument("--headless=new")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        try:
            from webdriver_manager.chrome import ChromeDriverManager
            return webdriver.Chrome(
                service=ChromeService(ChromeDriverManager().install()),
                options=options,
            )
        except Exception:
            return webdriver.Chrome(options=options)

    options = EdgeOptions()
    if headless:
        options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    try:
        from webdriver_manager.microsoft import EdgeChromiumDriverManager
        return webdriver.Edge(
            service=EdgeService(EdgeChromiumDriverManager().install()),
            options=options,
        )
    except Exception:
        return webdriver.Edge(options=options)


@pytest.mark.browser
class StudentSearchFunctionalTests(unittest.TestCase):
    """Gerçek tarayıcı üzerinden öğrenci sorgulama akışını doğrular."""

    @classmethod
    def setUpClass(cls):
        cls.base_url = os.environ.get("APP_BASE_URL", "http://127.0.0.1:8000").rstrip("/")
        cls.browser = _build_browser()
        cls.wait = WebDriverWait(cls.browser, 10)

    @classmethod
    def tearDownClass(cls):
        if getattr(cls, "browser", None) is not None:
            cls.browser.quit()

    def test_s1_initial_page_shows_form_and_message_without_result(self):
        self.browser.get(self.base_url + "/")

        heading = self.browser.find_element(By.TAG_NAME, "h1")
        self.assertEqual(heading.text, "Öğrenci Sorgulama")

        student_no_input = self.browser.find_element(By.ID, "student-no")
        self.assertEqual(student_no_input.get_attribute("name"), "student_no")

        search_button = self.browser.find_element(By.ID, "search-button")
        self.assertTrue(search_button.is_displayed())

        message = self.browser.find_element(By.ID, "search-message")
        self.assertEqual(message.text, "Öğrenci numarası giriniz.")

        self.assertEqual(self.browser.find_elements(By.ID, "student-result"), [])

    # S2 tarayici testi ilk calistirmada gecti.
    def test_s2_user_searches_20260001_and_sees_ada_deniz(self):
        self.browser.get(self.base_url + "/")

        student_no_input = self.browser.find_element(By.ID, "student-no")
        student_no_input.clear()
        student_no_input.send_keys("20260001")
        self.browser.find_element(By.ID, "search-button").click()

        result_card = self.wait.until(
            EC.presence_of_element_located((By.ID, "student-result"))
        )
        self.assertTrue(result_card.is_displayed())
        self.assertEqual(
            self.browser.find_element(By.ID, "result-student-no").text,
            "20260001",
        )
        self.assertEqual(
            self.browser.find_element(By.ID, "result-full-name").text,
            "Ada Deniz",
        )
        self.assertEqual(
            self.browser.find_element(By.ID, "search-message").text,
            "Öğrenci bulundu.",
        )

    def test_s4_unknown_student_no_shows_not_found_without_result(self):
        # Kullanıcı sorgulama sayfasını açar.
        self.browser.get(self.base_url + "/")

        # Kayıtlı olmayan bir numara yazıp aramayı başlatır.
        student_no_input = self.wait.until(
            EC.presence_of_element_located((By.ID, "student-no"))
        )
        student_no_input.clear()
        student_no_input.send_keys("99999999")
        self.browser.find_element(By.ID, "search-button").click()
        self.wait.until(EC.url_contains("student_no=99999999"))

        # Sayfa öğrencinin bulunamadığını bildirir.
        message = self.browser.find_element(By.ID, "search-message")
        self.assertEqual(message.text, "Öğrenci bulunamadı.")

        # Gösterilecek kayıt olmadığı için sonuç kartı sayfada yoktur.
        self.assertEqual(
            self.browser.find_elements(By.ID, "student-result"), []
        )
