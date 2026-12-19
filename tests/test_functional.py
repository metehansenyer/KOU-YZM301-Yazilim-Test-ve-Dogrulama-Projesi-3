"""Tarayıcı (Selenium) testleri.

Bu testler önceden başlatılmış bir uygulama sunucusuna bağlanır; pytest
sunucuyu kendiliğinden açmaz. Sunucu ayrı terminalde
`python manage.py runserver 127.0.0.1:8000` ile başlatılır ve testler
`python -m pytest -v` ile diğer testlerle birlikte çalışır.

Varsayılan tarayıcı Chrome/Chromium'dur; `BROWSER=edge` ile Microsoft Edge
kullanılabilir. `HEADLESS=0` tarayıcı penceresini gösterir. Her test kendi
tarayıcısını açıp kapattığı için testler birbirinden bağımsızdır.
"""
import os
import unittest

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.common.by import By
from selenium.webdriver.edge.service import Service as EdgeService
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


def _build_browser():
    browser_name = os.environ.get("BROWSER", "chrome").lower()

    if browser_name == "edge":
        options = webdriver.EdgeOptions()
    else:
        options = webdriver.ChromeOptions()

    if os.environ.get("HEADLESS", "1") != "0":
        options.add_argument("--headless=new")
    options.add_argument("--window-size=1280,900")
    options.add_argument("--disable-dev-shm-usage")
    if os.environ.get("CHROME_NO_SANDBOX") == "1":
        options.add_argument("--no-sandbox")
    if os.environ.get("CHROME_BINARY"):
        options.binary_location = os.environ["CHROME_BINARY"]

    driver_path = os.environ.get("CHROMEDRIVER")
    if browser_name == "edge":
        service = EdgeService(executable_path=driver_path) if driver_path else EdgeService()
        return webdriver.Edge(service=service, options=options)
    service = ChromeService(executable_path=driver_path) if driver_path else ChromeService()
    return webdriver.Chrome(service=service, options=options)


@pytest.mark.browser
class StudentSearchFunctionalTests(unittest.TestCase):
    """Gerçek tarayıcı üzerinden öğrenci sorgulama akışını doğrular."""

    def setUp(self):
        self.browser = _build_browser()
        self.browser.set_page_load_timeout(10)
        self.wait = WebDriverWait(self.browser, 10)
        self.base_url = os.environ.get("BASE_URL", "http://127.0.0.1:8000").rstrip("/")

    def tearDown(self):
        if hasattr(self, "browser"):
            self.browser.quit()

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

    def _search_on_current_page(self, student_no):
        """Açık sayfadaki formla arama yapar ve yeni sayfanın yüklenmesini bekler."""
        old_page = self.browser.find_element(By.TAG_NAME, "html")
        student_no_input = self.browser.find_element(By.ID, "student-no")
        student_no_input.clear()
        student_no_input.send_keys(student_no)
        self.browser.find_element(By.ID, "search-button").click()
        self.wait.until(EC.staleness_of(old_page))
        self.wait.until(EC.presence_of_element_located((By.ID, "search-message")))

    def test_s7_consecutive_searches_update_result_and_remove_old_card(self):
        # Kullanıcı sayfayı bir kez açar; bütün aramaları aynı akışta yapar.
        self.browser.get(self.base_url + "/")

        # İlk aramada Ada Deniz'in kartını görür.
        self._search_on_current_page("20260001")
        self.assertEqual(
            self.browser.find_element(By.ID, "search-message").text,
            "Öğrenci bulundu.",
        )
        self.assertEqual(
            self.browser.find_element(By.ID, "result-student-no").text,
            "20260001",
        )
        self.assertEqual(
            self.browser.find_element(By.ID, "result-full-name").text,
            "Ada Deniz",
        )

        # Aynı sayfadan ikinci numarayı arar; kart Ege Kaya ile güncellenir.
        self._search_on_current_page("20260002")
        self.assertEqual(
            self.browser.find_element(By.ID, "search-message").text,
            "Öğrenci bulundu.",
        )
        self.assertEqual(
            len(self.browser.find_elements(By.ID, "student-result")), 1
        )
        self.assertEqual(
            self.browser.find_element(By.ID, "result-student-no").text,
            "20260002",
        )
        self.assertEqual(
            self.browser.find_element(By.ID, "result-full-name").text,
            "Ege Kaya",
        )

        # Son olarak kayıtlı olmayan bir numara arar.
        self._search_on_current_page("99999999")
        self.assertEqual(
            self.browser.find_element(By.ID, "search-message").text,
            "Öğrenci bulunamadı.",
        )

        # Önceki aramadan kalan kart artık sayfada yoktur.
        self.assertEqual(
            self.browser.find_elements(By.ID, "student-result"), []
        )
        self.assertEqual(
            self.browser.find_elements(By.ID, "result-full-name"), []
        )
        self.assertNotIn("Ege Kaya", self.browser.find_element(By.TAG_NAME, "body").text)
