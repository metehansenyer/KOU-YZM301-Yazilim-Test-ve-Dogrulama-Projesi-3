# Ödev 3 — TDD ile Öğrenci Sorgulama (Grup 9)

Öğrenci numarasıyla sorgulama yapan tek sayfalık bir Django prototipi. `/`
adresindeki form numarayı `GET` ile `student_no` parametresinde gönderir; kayıt
bulunursa ad ve numara sonuç kartında gösterilir. Veritabanı yoktur; dört
kurgusal kayıt `student_data.py` dosyasındadır. Ek senaryo (E1): numaranın
çevresindeki boşluklar temizlenir.

GitHub: https://github.com/metehansenyer/KOU-YZM301-Yazilim-Test-ve-Dogrulama-Projesi-3
Rapor: `rapor.pdf`

## Kurulum

Python 3.12 veya üstü gerekir. Komutlar bu README'nin bulunduğu klasörde çalıştırılır.

```bash
python -m venv .venv
```

Sanal ortam Windows PowerShell'de `.venv\Scripts\Activate.ps1`, Linux/macOS'ta
`source .venv/bin/activate` ile etkinleştirilir. Ardından:

```bash
python -m pip install -r requirements.txt
python manage.py check
```

## Çalıştırma

```bash
python manage.py runserver 127.0.0.1:8000
```

Uygulama http://127.0.0.1:8000/ adresinde açılır.

## Testler

Tarayıcı testleri çalışan sunucuya bağlanır; pytest sunucuyu kendisi açmaz.
Sanal ortam iki terminalde de etkin olmalıdır.

**Terminal 1:** `python manage.py runserver 127.0.0.1:8000`

**Terminal 2:**

```bash
python -m pytest -v
```

Beklenen sonuç: **23 passed** (8 birim, 11 görünüm, 4 Selenium testi).

Sunucu ve tarayıcı olmadan yalnız birim ve görünüm testleri:

```bash
python -m pytest -m "not browser" -v
```

Selenium varsayılan olarak penceresiz Chrome/Chromium kullanır. İsteğe bağlı ayarlar:

| Ortam değişkeni | Etkisi |
|---|---|
| `BROWSER=edge` | Chrome yerine Microsoft Edge kullanır |
| `HEADLESS=0` | Tarayıcı penceresini gösterir |
| `BASE_URL` | Sunucu adresi (varsayılan `http://127.0.0.1:8000`) |

PowerShell'de örnek: `$env:BROWSER="edge"; python -m pytest -v`

## Dosyalar

| Dosya | İçerik |
|---|---|
| `student_search.py` | `find_student(students, student_no)`: tam eşleşen kaydın kopyası ya da `None` |
| `students/views.py`, `students/templates/students/search.html` | Sorgu sayfası, mesajlar ve sonuç kartı |
| `tests/test_student_search.py` | Birim testleri (S2–S6, S8, E1) |
| `tests/test_views.py` | Tarayıcısız Django yanıt testleri (S1–S4, S6, E1) |
| `tests/test_functional.py` | Selenium testleri (S1, S2, S4, S7) |
| `rapor.pdf`, `RAPOR_TABLOLARI.md`, `rapor/` | Rapor, tablolar ve kanıt çıktıları |
