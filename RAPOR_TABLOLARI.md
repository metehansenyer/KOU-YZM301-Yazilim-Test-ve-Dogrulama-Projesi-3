# Rapor Tabloları

Grup numarası: 9  
Public GitHub deposu: https://github.com/metehansenyer/KOU-YZM301-Yazilim-Test-ve-Dogrulama-Projesi-3  
Ortam (son toplu çalıştırma): macOS 27.2.1, Python 3.12.16, Django 5.2.19, pytest 8.4.2, pytest-django 4.14.0, Selenium 4.52.0, Google Chrome 159.0.8154.60. Geliştirme sırasında Windows 11 ve Microsoft Edge de kullanıldı (`BROWSER=edge`).  
Son test komutu: `python manage.py runserver 127.0.0.1:8000` açıkken `python -m pytest -v`

## 1. Senaryolar, testler ve son durum

Her senaryo için yazılan testler, kullanılan araçlar ve son çalıştırmadaki sonuçlar aşağıdadır.

| Senaryo | Beklenen sonuç | Test adı / araç | Sonuç |
|---|---|---|---|
| S1 | Form ve `Öğrenci numarası giriniz.` mesajı görünür; sonuç kartı yoktur. | `test_s1_page_heading`, `test_s1_page_has_get_search_form`, `test_s1_page_has_student_no_input_and_search_button`, `test_s1_page_shows_enter_number_message`, `test_s1_page_has_no_result_card` / pytest-django; `test_s1_initial_page_shows_form_and_message_without_result` / Selenium | Geçti (sunucu açıkken `python -m pytest -v`, 23/23). |
| S2 | `20260001` için Ada Deniz ve numarası görünür. | `test_s2_find_student_returns_ada_deniz_for_20260001` / pytest; `test_s2_search_20260001_shows_ada_deniz_result_card` / pytest-django; `test_s2_user_searches_20260001_and_sees_ada_deniz` / Selenium | Geçti (sunucu açıkken `python -m pytest -v`, 23/23). Birim ve görünüm testleri RED–GREEN döngüsüyle geliştirildi; tarayıcı testi, view ve sonuç kartı önceki adımda eklendiği için ilk çalıştırmada geçti. |
| S3 | `20260002` için Ege Kaya görünür. | `test_s3_find_student_returns_ege_kaya_for_20260002` / pytest; `test_s3_search_20260002_shows_ege_kaya_result_card` / pytest-django | Geçti (sunucu açıkken `python -m pytest -v`, 23/23). Testler ilk çalıştırmada geçti; S2 kodu zaten tam eşleşme yapıyordu. |
| S4 | `99999999` için `None`; bulunamadı mesajı, sonuç kartı yok. | `test_s4_unknown_student_no_returns_none` / pytest; `test_s4_unknown_student_shows_not_found_message_without_result_card` / pytest-django; `test_s4_unknown_student_no_shows_not_found_without_result` / Selenium | Geçti (sunucu açıkken `python -m pytest -v`, 23/23). |
| S5 | `2026` tam numarayla eşleşmez; `None`. | `test_s5_partial_student_no_returns_none` / pytest | Geçti (sunucu açıkken `python -m pytest -v`, 23/23). Test ilk çalıştırmada geçti; kod değişmedi. |
| S6 | Boş sorgu için `None`; numara girme mesajı, sonuç kartı yok. | `test_s6_empty_student_no_returns_none` / pytest; `test_s6_empty_search_shows_enter_number_message_without_result_card` / pytest-django | Geçti (sunucu açıkken `python -m pytest -v`, 23/23). Testler ilk çalıştırmada geçti; boş dize kontrolü S1–S2 kodunda zaten vardı. |
| S7 | Aynı tarayıcıda `20260001 → 20260002 → 99999999`; sonuç yenilenir, son adımda eski kart kalmaz. | `test_s7_consecutive_searches_update_result_and_remove_old_card` / Selenium | Geçti (sunucu açıkken `python -m pytest -v`, 23/23). Test ilk çalıştırmada geçti; view her istekte yalnız o sorgunun sonucunu gösterdiği için kod değişmedi. View, bulunamayan aramada önceki kartı gösterecek şekilde geçici olarak bozulduğunda test son adımda başarısız oldu. |
| S8 | Kaynak liste, kayıtlar ve sıra korunur; tekrar sorgu aynı sonucu verir. | `test_s8_search_does_not_modify_list_and_repeats_same_result` / pytest | Geçti (sunucu açıkken `python -m pytest -v`, 23/23). Test ilk çalıştırmada geçti; `find_student` kaydın kopyasını döndürdüğü için kod değişmedi. |
| E1 — boşluklu giriş | Dış boşluklar temizlenir; ` 20260001 ` için Ada Deniz bulunur; yalnız boşluk girilmesi boş sorgu sayılır. | `test_e1_student_no_with_surrounding_spaces_finds_student`, `test_e1_only_spaces_is_treated_as_empty_search` / pytest; `test_e1_search_with_surrounding_spaces_shows_ada_deniz`, `test_e1_only_spaces_search_is_treated_as_empty` / pytest-django | Geçti (sunucu açıkken `python -m pytest -v`, 23/23). RED aşamasında 4 testten 3'ü başarısızdı; `.strip()` eklenince hepsi geçti. |

## 2. İki RED–GREEN döngüsü

Grubun gerçekleştirdiği iki RED–GREEN döngüsü ve GitHub commit bağlantıları aşağıdadır.

| Senaryo | RED commit bağlantısı ve başarısızlık nedeni | GREEN commit bağlantısı ve sonuç |
|---|---|---|
| S1 | [596f272](https://github.com/metehansenyer/KOU-YZM301-Yazilim-Test-ve-Dogrulama-Projesi-3/commit/596f272) — Sayfa yalnız `Başlangıç sayfası` gösteriyordu; başlık, GET formu, numara kutusu/düğme ve `Öğrenci numarası giriniz.` mesajı olmadığı için 4 görünüm testi ve S1 Selenium testi (`'Başlangıç sayfası' != 'Öğrenci Sorgulama'`) başarısız oldu; sonuç kartının olmaması testi geçti (5 başarısız, 1 geçti). | [437d7a1](https://github.com/metehansenyer/KOU-YZM301-Yazilim-Test-ve-Dogrulama-Projesi-3/commit/437d7a1) — `search.html` dosyasına başlık, form ve mesaj, `views.py` dosyasına mesaj bağlamı eklendi; 6 S1 testinin tamamı (5 görünüm, 1 Selenium) geçti. |
| S2 | [b40df4b](https://github.com/metehansenyer/KOU-YZM301-Yazilim-Test-ve-Dogrulama-Projesi-3/commit/b40df4b) — `find_student` henüz yazılmadığı için `NotImplementedError` verdi; `20260001` için Ada Deniz kaydı dönmedi, birim testi başarısız oldu. | [8fe7c9a](https://github.com/metehansenyer/KOU-YZM301-Yazilim-Test-ve-Dogrulama-Projesi-3/commit/8fe7c9a) — `find_student` listede numarası birebir eşleşen kaydın kopyasını, yoksa `None` döndürecek şekilde yazıldı; test geçti. |

## 3. Üyeler, GitHub hesapları ve katkılar

Grubun dört üyesi ve projeye somut katkıları aşağıdadır.

| Ad soyad | Öğrenci numarası | GitHub kullanıcı adı | Somut katkı | Commit bağlantısı |
|---|---|---|---|---|
| Metehan Şenyer | 230229047 | metehansenyer | GitHub deposunun kurulması ve başlangıç projesi; S1 görünüm testleri ve Selenium testi; `search.html` başlık, form ve mesaj, `views.py` mesaj bağlamı; S7 ardışık sorgu Selenium testi; grubun commit'lerinin ve son toplu test çalıştırmasının kontrolü; rapor ve kanıtların hazırlanması | [Initial project](https://github.com/metehansenyer/KOU-YZM301-Yazilim-Test-ve-Dogrulama-Projesi-3/commit/27dadeb), [S1 RED](https://github.com/metehansenyer/KOU-YZM301-Yazilim-Test-ve-Dogrulama-Projesi-3/commit/596f272), [S1 GREEN](https://github.com/metehansenyer/KOU-YZM301-Yazilim-Test-ve-Dogrulama-Projesi-3/commit/437d7a1), [S7](https://github.com/metehansenyer/KOU-YZM301-Yazilim-Test-ve-Dogrulama-Projesi-3/commit/f0f770d) |
| Aslı Sudenur Şahin | 240229078 | aslisudesahin | S2 birim, görünüm ve Selenium testleri; `find_student` tam eşleşme kodu, `views.py` sorgu mantığı ve `search.html` sonuç kartı; Selenium tarayıcı çatısı (varsayılan Chrome, `BROWSER=edge` ile Edge); S3 birim ve görünüm testleri ; Üye 1'in S1 commit'lerinin incelenmesi| [S2 RED](https://github.com/metehansenyer/KOU-YZM301-Yazilim-Test-ve-Dogrulama-Projesi-3/commit/b40df4b), [S2 GREEN](https://github.com/metehansenyer/KOU-YZM301-Yazilim-Test-ve-Dogrulama-Projesi-3/commit/8fe7c9a), [S2 sonuç kartı](https://github.com/metehansenyer/KOU-YZM301-Yazilim-Test-ve-Dogrulama-Projesi-3/commit/9482fdb), [S2 Selenium GREEN](https://github.com/metehansenyer/KOU-YZM301-Yazilim-Test-ve-Dogrulama-Projesi-3/commit/d44053d), [S3](https://github.com/metehansenyer/KOU-YZM301-Yazilim-Test-ve-Dogrulama-Projesi-3/commit/b26ce50) |
| Beyza Nur Ulukuş | 240229076 | beyzanurulukus1 | S4 birim, görünüm ve Selenium testleri ile bulunamadı mesajı; S5 kısmi eşleşme testi; Üye 2'nin S2–S3 kodunun incelenmesi | [S4 RED](https://github.com/metehansenyer/KOU-YZM301-Yazilim-Test-ve-Dogrulama-Projesi-3/commit/f88668e), [S4 GREEN](https://github.com/metehansenyer/KOU-YZM301-Yazilim-Test-ve-Dogrulama-Projesi-3/commit/8a1d017), [S5](https://github.com/metehansenyer/KOU-YZM301-Yazilim-Test-ve-Dogrulama-Projesi-3/commit/06a7a31) |
| Pınar Erva Gündağ | 240229073 | pnarerva | S6 boş arama birim ve görünüm testleri; S8 liste/sıra korunumu birim testi; E1 boşluklu giriş testleri ve kodu (`student_search.py`, `views.py`); Üye 3'ün S4–S5 commit'lerinin incelenmesi; ZIP teslimi | [E1 RED](https://github.com/metehansenyer/KOU-YZM301-Yazilim-Test-ve-Dogrulama-Projesi-3/commit/32d9aa7), [E1 GREEN](https://github.com/metehansenyer/KOU-YZM301-Yazilim-Test-ve-Dogrulama-Projesi-3/commit/53b6bc5), [S6](https://github.com/metehansenyer/KOU-YZM301-Yazilim-Test-ve-Dogrulama-Projesi-3/commit/0bb3844), [S8](https://github.com/metehansenyer/KOU-YZM301-Yazilim-Test-ve-Dogrulama-Projesi-3/commit/654eb7d) |
