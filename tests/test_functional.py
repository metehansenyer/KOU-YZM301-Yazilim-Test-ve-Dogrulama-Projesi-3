"""Selenium yaşam döngüsü çatısı; henüz test metodu yoktur.

İlk tarayıcı testinizi bu sınıfa test_ ile başlayan bir metot olarak ekleyiniz.
Metot yalnızca self alır; pytest fixture parametresi eklemeyiniz.
Sunucuyu ayrı terminalde başlatınız. pytest sunucuyu kendiliğinden açmaz.
"""
import os
import unittest

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


@pytest.mark.browser
class StudentSearchFunctionalTests(unittest.TestCase):
    def setUp(self):
        options = webdriver.ChromeOptions()
        if os.environ.get("HEADLESS", "1") == "1":
            options.add_argument("--headless=new")
        options.add_argument("--window-size=1280,900")
        options.add_argument("--disable-dev-shm-usage")
        if os.environ.get("CHROME_NO_SANDBOX") == "1":
            options.add_argument("--no-sandbox")
        if os.environ.get("CHROME_BINARY"):
            options.binary_location = os.environ["CHROME_BINARY"]
        service = (
            Service(executable_path=os.environ["CHROMEDRIVER"])
            if os.environ.get("CHROMEDRIVER")
            else Service()
        )
        self.browser = webdriver.Chrome(service=service, options=options)
        self.browser.set_page_load_timeout(10)
        self.wait = WebDriverWait(self.browser, 5)
        self.base_url = os.environ.get("BASE_URL", "http://127.0.0.1:8000")

    def tearDown(self):
        if hasattr(self, "browser"):
            self.browser.quit()

    def test_s1_initial_page_shows_form_and_message_without_result(self):
        # Kullanıcı sorgulama sayfasını ilk kez açar.
        self.browser.get(self.base_url + "/")

        # Sayfa başlığında "Öğrenci Sorgulama" görür.
        heading = self.wait.until(
            EC.presence_of_element_located((By.TAG_NAME, "h1"))
        )
        self.assertEqual(heading.text, "Öğrenci Sorgulama")

        # Numara kutusu ve arama düğmesi görünür durumdadır.
        student_no_input = self.browser.find_element(By.ID, "student-no")
        self.assertTrue(student_no_input.is_displayed())
        self.assertEqual(student_no_input.get_attribute("value"), "")
        search_button = self.browser.find_element(By.ID, "search-button")
        self.assertTrue(search_button.is_displayed())

        # Yönlendirme mesajı numara girmesini ister.
        message = self.browser.find_element(By.ID, "search-message")
        self.assertEqual(message.text, "Öğrenci numarası giriniz.")

        # Henüz arama yapılmadığı için sonuç kartı sayfada yoktur.
        self.assertEqual(
            self.browser.find_elements(By.ID, "student-result"), []
        )

    def test_s2_user_searches_20260001_and_sees_ada_deniz(self):
        # Kullanıcı ana sayfayı açar.
        self.browser.get(self.base_url + "/")

        # Arama kutusuna 20260001 yazar ve Ara düğmesine basar.
        student_no_input = self.browser.find_element(By.ID, "student-no")
        student_no_input.clear()
        student_no_input.send_keys("20260001")
        self.browser.find_element(By.ID, "search-button").click()

        # Sonuç kartında Ada Deniz ve 20260001 bilgilerinin göründüğünü doğrular.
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
