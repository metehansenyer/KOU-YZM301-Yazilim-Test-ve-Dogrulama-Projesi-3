# Rapor Tabloları

Köşeli parantezli alanlar gerçek çalışma sonuçları ve GitHub bağlantılarıyla
doldurulmalıdır. Aşağıdaki örnek satırlar yapılmış bir çalışmayı temsil etmez.

Grup numarası: [Grup]  
Public GitHub deposu: [Tam depo adresi]  
Ortam: [Python, paketler ve tarayıcı sürümleri]  
Son test komutu: [Çalıştırılan komut]

Teslim edilen kod ve testler, GitHub'daki projeyle uyumlu olmalıdır.

## 1. Senaryolar, testler ve son durum

S1 ve E1 satırları örnek yazım içerir. Aynı senaryoyu doğrulayan birden fazla test
aynı satırda gösterilebilir. S1 satırında grubun eklediği testler belirtilir.

| Senaryo | Beklenen sonuç | Test adı / araç | Sonuç |
|---|---|---|---|
| S1 — örnek yazım | Form ve `Öğrenci numarası giriniz.` mesajı görünür; sonuç kartı yoktur. | [Kendi S1 görünüm testiniz] / pytest-django; [kendi S1 tarayıcı testiniz] / Selenium | [Son çalıştırmadaki gerçek sonuç; çalıştırmadan “geçti” yazmayınız.] |
| S2 | `20260001` için Ada Deniz ve numarası görünür. | [Birim, görünüm, tarayıcı test adları] | [Gerçek sonuç] |
| S3 | `20260002` için Ege Kaya görünür. | [Birim ve görünüm test adları] | [Gerçek sonuç] |
| S4 | `99999999` için `None`; bulunamadı mesajı, sonuç kartı yok. | [Birim, görünüm, tarayıcı test adları] | [Gerçek sonuç] |
| S5 | `2026` tam numarayla eşleşmez; `None`. | [Birim test adı] | [Gerçek sonuç] |
| S6 | Boş sorgu için `None`; numara girme mesajı, sonuç kartı yok. | `test_s6_empty_student_no_returns_none` / pytest; `test_s6_empty_search_shows_enter_number_message_without_result_card` / pytest-django | Geçti (22 testin tamamı geçti). Testler ilk çalıştırmada geçti; boş dize kontrolü S1–S2 kodunda zaten vardı. |
| S7 | Aynı tarayıcıda `20260001 → 20260002 → 99999999`; sonuç yenilenir, son adımda eski kart kalmaz. | [Tarayıcı test adı] | [Gerçek sonuç] |
| S8 | Kaynak liste, kayıtlar ve sıra korunur; tekrar sorgu aynı sonucu verir. | `test_s8_search_does_not_modify_list_and_repeats_same_result` / pytest | Geçti. Test ilk çalıştırmada geçti; `find_student` kaydın kopyasını döndürdüğü için kod değişmedi. |
| E1 — boşluklu giriş | Dış boşluklar temizlenir; ` 20260001 ` için Ada Deniz bulunur; yalnız boşluk girilmesi boş sorgu sayılır. | `test_e1_student_no_with_surrounding_spaces_finds_student`, `test_e1_only_spaces_is_treated_as_empty_search` / pytest; `test_e1_search_with_surrounding_spaces_shows_ada_deniz`, `test_e1_only_spaces_search_is_treated_as_empty` / pytest-django | Geçti. RED aşamasında 4 testten 3'ü başarısızdı; `.strip()` eklenince hepsi geçti. |

## 2. İki RED–GREEN döngüsü

Grubun gerçekleştirdiği iki döngü için ilgili GitHub commit bağlantıları ve
sonuçlar yazılır. S1 ve S2 aşağıda yalnız örnek olarak kullanılmıştır.

| Senaryo | RED commit bağlantısı ve başarısızlık nedeni | GREEN commit bağlantısı ve sonuç |
|---|---|---|
| S1 — örnek | [Gerçek bağlantı] — [Eklenen testte gözlenen eksik davranış] | [Gerçek bağlantı] — [Testi geçiren değişiklik ve sonuç] |
| S2 — örnek | [Gerçek bağlantı] — [Beklenen kaydın neden bulunamadığı] | [Gerçek bağlantı] — [Doğru kaydı döndüren değişiklik ve sonuç] |

## 3. Üyeler, GitHub hesapları ve katkılar

Grubun 4–5 üyesinin tamamı tabloda yer almalıdır. Somut katkı test, uygulama veya
kod incelemesiyle ilişkilendirilir. Eşli çalışmada üyelerin rolleri açıklanır.

| Ad soyad | Öğrenci numarası | GitHub kullanıcı adı | Somut katkı | Commit bağlantısı |
|---|---|---|---|---|
| [Üye 1] | [Numara] | [Hesap] | [Örn. kendi S1 testleri ve ilgili kod; gerçek katkınızla değiştiriniz.] | [Gerçek bağlantı] |
| [Üye 2] | [Numara] | [Hesap] | [Gerçek katkı] | [Gerçek bağlantı] |
| [Üye 3] | [Numara] | [Hesap] | [Gerçek katkı] | [Gerçek bağlantı] |
| Pınar Erva Gündağ | 240229073 | pnarerva | S6 boş arama birim ve görünüm testleri; S8 liste/sıra korunumu birim testi; E1 boşluklu giriş testleri ve kodu (`student_search.py`, `views.py`); Üye 3'ün S4–S5 commit'lerinin incelenmesi; ZIP teslimi | [E1 RED](https://github.com/metehansenyer/KOU-YZM301-Yazilim-Test-ve-Dogrulama-Projesi-3/commit/1eb1b95), [E1 GREEN](https://github.com/metehansenyer/KOU-YZM301-Yazilim-Test-ve-Dogrulama-Projesi-3/commit/c38b12d), [S6](https://github.com/metehansenyer/KOU-YZM301-Yazilim-Test-ve-Dogrulama-Projesi-3/commit/2c34bd9), [S8](https://github.com/metehansenyer/KOU-YZM301-Yazilim-Test-ve-Dogrulama-Projesi-3/commit/14168b8) |

Tablolar bir uygulama görüntüsü, bir RED–GREEN karşılaştırması ve son toplu test
çıktısıyla desteklenir. Her test için ayrı ekran görüntüsü gerekmez.
