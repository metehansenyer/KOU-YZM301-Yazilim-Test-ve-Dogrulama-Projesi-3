# Rapor Tabloları

Köşeli parantezli alanlar gerçek çalışma sonuçları ve GitHub bağlantılarıyla
doldurulmalıdır. Aşağıdaki örnek satırlar yapılmış bir çalışmayı temsil etmez.

Grup numarası: 9  
Public GitHub deposu: https://github.com/metehansenyer/KOU-YZM301-Yazilim-Test-ve-Dogrulama-Projesi-3  
Ortam: Windows 11, Python 3.14.3, Django 5.2.19, pytest 8.4.2, pytest-django 4.14.0, Selenium 4.52.0, Microsoft Edge 158.0.4370.61  
Son test komutu: `python manage.py runserver 127.0.0.1:8000` açıkken `python -m pytest -v`

Teslim edilen kod ve testler, GitHub'daki projeyle uyumlu olmalıdır.

## 1. Senaryolar, testler ve son durum

S1 ve E1 satırları örnek yazım içerir. Aynı senaryoyu doğrulayan birden fazla test
aynı satırda gösterilebilir. S1 satırında grubun eklediği testler belirtilir.

| Senaryo | Beklenen sonuç | Test adı / araç | Sonuç |
|---|---|---|---|
| S1 | Form ve `Öğrenci numarası giriniz.` mesajı görünür; sonuç kartı yoktur. | `test_s1_page_heading`, `test_s1_page_has_get_search_form`, `test_s1_page_has_student_no_input_and_search_button`, `test_s1_page_shows_enter_number_message`, `test_s1_page_has_no_result_card` / pytest-django; `test_s1_initial_page_shows_form_and_message_without_result` / Selenium | Geçti (sunucu açıkken `python -m pytest -v`, 22/22). |
| S2 | `20260001` için Ada Deniz ve numarası görünür. | `test_s2_find_student_returns_ada_deniz_for_20260001` / pytest; `test_s2_search_20260001_shows_ada_deniz_result_card` / pytest-django; `test_s2_user_searches_20260001_and_sees_ada_deniz` / Selenium | Geçti (sunucu açıkken `python -m pytest -v`, 22/22). |
| S3 | `20260002` için Ege Kaya görünür. | `test_s3_find_student_returns_ege_kaya_for_20260002` / pytest; `test_s3_search_20260002_shows_ege_kaya_result_card` / pytest-django | Geçti (sunucu açıkken `python -m pytest -v`, 22/22). Testler ilk çalıştırmada geçti; S2 kodu zaten tam eşleşme yapıyordu. |
| S4 | `99999999` için `None`; bulunamadı mesajı, sonuç kartı yok. | `test_s4_unknown_student_no_returns_none` / pytest; `test_s4_unknown_student_shows_not_found_message_without_result_card` / pytest-django; `test_s4_unknown_student_no_shows_not_found_without_result` / Selenium | Geçti (sunucu açıkken `python -m pytest -v`, 22/22). |
| S5 | `2026` tam numarayla eşleşmez; `None`. | `test_s5_partial_student_no_returns_none` / pytest | Geçti (sunucu açıkken `python -m pytest -v`, 22/22). Test ilk çalıştırmada geçti; kod değişmedi. |
| S6 | Boş sorgu için `None`; numara girme mesajı, sonuç kartı yok. | `test_s6_empty_student_no_returns_none` / pytest; `test_s6_empty_search_shows_enter_number_message_without_result_card` / pytest-django | Geçti (sunucu açıkken `python -m pytest -v`, 22/22). Testler ilk çalıştırmada geçti; boş dize kontrolü S1–S2 kodunda zaten vardı. |
| S7 | Aynı tarayıcıda `20260001 → 20260002 → 99999999`; sonuç yenilenir, son adımda eski kart kalmaz. | [Üye 1 S7 Selenium testini ekleyince yazılacak] | [Son çalıştırmadaki gerçek sonuç] |
| S8 | Kaynak liste, kayıtlar ve sıra korunur; tekrar sorgu aynı sonucu verir. | `test_s8_search_does_not_modify_list_and_repeats_same_result` / pytest | Geçti (sunucu açıkken `python -m pytest -v`, 22/22). Test ilk çalıştırmada geçti; `find_student` kaydın kopyasını döndürdüğü için kod değişmedi. |
| E1 — boşluklu giriş | Dış boşluklar temizlenir; ` 20260001 ` için Ada Deniz bulunur; yalnız boşluk girilmesi boş sorgu sayılır. | `test_e1_student_no_with_surrounding_spaces_finds_student`, `test_e1_only_spaces_is_treated_as_empty_search` / pytest; `test_e1_search_with_surrounding_spaces_shows_ada_deniz`, `test_e1_only_spaces_search_is_treated_as_empty` / pytest-django | Geçti (sunucu açıkken `python -m pytest -v`, 22/22). RED aşamasında 4 testten 3'ü başarısızdı; `.strip()` eklenince hepsi geçti. |

## 2. İki RED–GREEN döngüsü

Grubun gerçekleştirdiği iki döngü için ilgili GitHub commit bağlantıları ve
sonuçlar yazılır. S1 ve S2 aşağıda yalnız örnek olarak kullanılmıştır.

| Senaryo | RED commit bağlantısı ve başarısızlık nedeni | GREEN commit bağlantısı ve sonuç |
|---|---|---|
| S1 | [596f272](https://github.com/metehansenyer/KOU-YZM301-Yazilim-Test-ve-Dogrulama-Projesi-3/commit/596f272) — Sayfa yalnız `Başlangıç sayfası` gösteriyordu; başlık, GET formu, numara kutusu/düğme ve `Öğrenci numarası giriniz.` mesajı olmadığı için 4 görünüm testi başarısız oldu. | [437d7a1](https://github.com/metehansenyer/KOU-YZM301-Yazilim-Test-ve-Dogrulama-Projesi-3/commit/437d7a1) — `search.html` dosyasına başlık, form ve mesaj, `views.py` dosyasına mesaj bağlamı eklendi; 5 S1 görünüm testi geçti. |
| S2 | [b40df4b](https://github.com/metehansenyer/KOU-YZM301-Yazilim-Test-ve-Dogrulama-Projesi-3/commit/b40df4b) — `find_student` henüz yazılmadığı için `NotImplementedError` verdi; `20260001` için Ada Deniz kaydı dönmedi, birim testi başarısız oldu. | [8fe7c9a](https://github.com/metehansenyer/KOU-YZM301-Yazilim-Test-ve-Dogrulama-Projesi-3/commit/8fe7c9a) — `find_student` listede numarası birebir eşleşen kaydın kopyasını, yoksa `None` döndürecek şekilde yazıldı; test geçti. |

## 3. Üyeler, GitHub hesapları ve katkılar

Grubun 4–5 üyesinin tamamı tabloda yer almalıdır. Somut katkı test, uygulama veya
kod incelemesiyle ilişkilendirilir. Eşli çalışmada üyelerin rolleri açıklanır.

| Ad soyad | Öğrenci numarası | GitHub kullanıcı adı | Somut katkı | Commit bağlantısı |
|---|---|---|---|---|
| Metehan Şenyer | 230229047 | metehansenyer | GitHub deposunun kurulması ve başlangıç projesi; S1 görünüm testleri ve Selenium testi; `search.html` başlık, form ve mesaj, `views.py` mesaj bağlamı | [Initial project](https://github.com/metehansenyer/KOU-YZM301-Yazilim-Test-ve-Dogrulama-Projesi-3/commit/27dadeb), [S1 RED](https://github.com/metehansenyer/KOU-YZM301-Yazilim-Test-ve-Dogrulama-Projesi-3/commit/596f272), [S1 GREEN](https://github.com/metehansenyer/KOU-YZM301-Yazilim-Test-ve-Dogrulama-Projesi-3/commit/437d7a1) |
| Aslı Sudenur Şahin | 240229078 | aslisudesahin | S2 birim, görünüm ve Selenium testleri; `find_student` tam eşleşme kodu, `views.py` sorgu mantığı ve `search.html` sonuç kartı; Selenium Edge desteği; S3 birim ve görünüm testleri | [S2 RED](https://github.com/metehansenyer/KOU-YZM301-Yazilim-Test-ve-Dogrulama-Projesi-3/commit/b40df4b), [S2 GREEN](https://github.com/metehansenyer/KOU-YZM301-Yazilim-Test-ve-Dogrulama-Projesi-3/commit/8fe7c9a), [S2 sonuç kartı](https://github.com/metehansenyer/KOU-YZM301-Yazilim-Test-ve-Dogrulama-Projesi-3/commit/9482fdb), [S2 Selenium GREEN](https://github.com/metehansenyer/KOU-YZM301-Yazilim-Test-ve-Dogrulama-Projesi-3/commit/8412705), [S3](https://github.com/metehansenyer/KOU-YZM301-Yazilim-Test-ve-Dogrulama-Projesi-3/commit/fa8f1b7) |
| Beyza Nur Ulukuş | 240229076 | beyzanurulukus1 | S4 birim, görünüm ve Selenium testleri ile bulunamadı mesajı; S5 kısmi eşleşme testi; Üye 2'nin S2–S3 kodunun incelenmesi | [S4 RED](https://github.com/metehansenyer/KOU-YZM301-Yazilim-Test-ve-Dogrulama-Projesi-3/commit/2be3142), [S4 GREEN](https://github.com/metehansenyer/KOU-YZM301-Yazilim-Test-ve-Dogrulama-Projesi-3/commit/c781500), [S5](https://github.com/metehansenyer/KOU-YZM301-Yazilim-Test-ve-Dogrulama-Projesi-3/commit/cfb6208) |
| Pınar Erva Gündağ | 240229073 | pnarerva | S6 boş arama birim ve görünüm testleri; S8 liste/sıra korunumu birim testi; E1 boşluklu giriş testleri ve kodu (`student_search.py`, `views.py`); Üye 3'ün S4–S5 commit'lerinin incelenmesi; ZIP teslimi | [E1 RED](https://github.com/metehansenyer/KOU-YZM301-Yazilim-Test-ve-Dogrulama-Projesi-3/commit/1eb1b95), [E1 GREEN](https://github.com/metehansenyer/KOU-YZM301-Yazilim-Test-ve-Dogrulama-Projesi-3/commit/c38b12d), [S6](https://github.com/metehansenyer/KOU-YZM301-Yazilim-Test-ve-Dogrulama-Projesi-3/commit/2c34bd9), [S8](https://github.com/metehansenyer/KOU-YZM301-Yazilim-Test-ve-Dogrulama-Projesi-3/commit/14168b8) |

Tablolar bir uygulama görüntüsü, bir RED–GREEN karşılaştırması ve son toplu test
çıktısıyla desteklenir. Her test için ayrı ekran görüntüsü gerekmez.
