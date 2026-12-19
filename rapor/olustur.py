"""rapor/rapor.html dosyasını RAPOR_TABLOLARI.md ve rapor/kanit/ içeriğinden üretir.

Kullanım (proje kökünde): python rapor/olustur.py .
PDF: rapor/rapor.html Chrome ile A4 olarak yazdırılır (rapor.pdf).
"""
import html
import re
import sys
from pathlib import Path

root = Path(sys.argv[1])
kanit = root / "rapor" / "kanit"
REPO = "https://github.com/metehansenyer/KOU-YZM301-Yazilim-Test-ve-Dogrulama-Projesi-3"


def inline(text):
    out, pos = [], 0
    pattern = re.compile(r"`([^`]+)`|\[([^\]]+)\]\(([^)]+)\)")
    for m in pattern.finditer(text):
        out.append(html.escape(text[pos:m.start()]))
        if m.group(1) is not None:
            out.append(f"<code>{html.escape(m.group(1))}</code>")
        else:
            out.append(f'<a href="{html.escape(m.group(3))}">{html.escape(m.group(2))}</a>')
        pos = m.end()
    out.append(html.escape(text[pos:]))
    return "".join(out)


def split_row(line):
    cells, buf, in_code = [], "", False
    for ch in line.strip().strip("|"):
        if ch == "`":
            in_code = not in_code
        if ch == "|" and not in_code:
            cells.append(buf.strip())
            buf = ""
        else:
            buf += ch
    cells.append(buf.strip())
    return cells


def tables(md):
    """Başlık → tablo HTML'i sözlüğü."""
    result, heading, rows = {}, None, []
    for line in md.splitlines() + [""]:
        if line.startswith("## "):
            heading = line[3:].strip()
        elif line.startswith("|"):
            rows.append(line)
        elif rows:
            head = split_row(rows[0])
            body = [split_row(r) for r in rows[2:]]
            h = "".join(f"<th>{inline(c)}</th>" for c in head)
            b = "".join("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>" for r in body)
            result[heading] = f"<table><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table>"
            rows = []
    return result


def header_value(md, key):
    m = re.search(rf"^{re.escape(key)}:\s*(.+?)\s*$", md, re.M)
    return inline(m.group(1)) if m else ""


def test_lines(name):
    text = (kanit / f"{name}.txt").read_text(encoding="utf-8")
    keep = [l for l in text.splitlines() if "::" in l and (" PASSED" in l or " FAILED" in l) and not l.startswith("FAILED ")]
    keep += [l for l in text.splitlines() if l.startswith("E   ") and ("AssertionError" in l or "NotImplementedError" in l)][:3]
    keep.append(text.strip().splitlines()[-1])
    out = []
    for l in keep:
        cls = "fail" if "FAILED" in l or l.startswith("E ") or " failed" in l else "pass"
        short = l.replace("tests/test_functional.py::StudentSearchFunctionalTests::", "tests/test_functional.py::…::")
        out.append(f'<span class="{cls}">{html.escape(short)}</span>')
    return "\n".join(out)


md = (root / "RAPOR_TABLOLARI.md").read_text(encoding="utf-8")
t = tables(md)
final_txt = html.escape((kanit / "final.txt").read_text(encoding="utf-8").rstrip())
final_txt = re.sub(r"(PASSED)", r'<span class="pass">\1</span>', final_txt)
final_txt = re.sub(r"(=+ \d+ passed[^\n]*)", r'<span class="pass">\1</span>', final_txt)

page = f"""<!doctype html>
<html lang="tr"><head><meta charset="utf-8"><title>YZM301 Ödev 3 Raporu — Grup 9</title>
<style>
@page {{ size: A4; margin: 16mm 14mm 16mm 14mm; }}
body {{ font-family: -apple-system, "Helvetica Neue", Arial, sans-serif; font-size: 10pt; line-height: 1.45; color: #1d1d1f; }}
h1 {{ font-size: 18pt; margin: 0 0 2pt; }}
h2 {{ font-size: 13pt; margin: 18pt 0 6pt; border-bottom: 1px solid #ccc; padding-bottom: 2pt; break-after: avoid; }}
h3 {{ font-size: 10.5pt; margin: 10pt 0 4pt; break-after: avoid; }}
.sub {{ color: #555; margin-bottom: 10pt; }}
.meta td {{ border: none; padding: 1pt 8pt 1pt 0; vertical-align: top; }}
.meta td:first-child {{ width: 17%; }}
table {{ border-collapse: collapse; width: 100%; font-size: 8.3pt; margin: 4pt 0 8pt; }}
th, td {{ border: 1px solid #bbb; padding: 3pt 4pt; vertical-align: top; text-align: left; overflow-wrap: break-word; }}
table {{ table-layout: fixed; }}
td code {{ overflow-wrap: anywhere; }}
.t1 th:nth-child(1) {{ width: 9%; }} .t1 th:nth-child(2) {{ width: 20%; }} .t1 th:nth-child(3) {{ width: 40%; }}
.t2 th:nth-child(1) {{ width: 7%; }}
.t3 th:nth-child(1) {{ width: 13%; }} .t3 th:nth-child(2) {{ width: 11%; }} .t3 th:nth-child(3) {{ width: 14%; }} .t3 th:nth-child(5) {{ width: 18%; }}
th {{ background: #eef0f3; }}
tr {{ break-inside: avoid; }}
code {{ font-family: Menlo, Consolas, monospace; font-size: 0.92em; background: #f3f3f3; padding: 0 2px; border-radius: 2px; }}
a {{ color: #0645ad; text-decoration: none; }}
pre {{ font-family: Menlo, Consolas, monospace; font-size: 6.9pt; line-height: 1.35; background: #fafafa; border: 1px solid #ddd; padding: 6pt; white-space: pre-wrap; overflow-wrap: anywhere; margin: 4pt 0; }}
.pass {{ color: #1a7f37; }} .fail {{ color: #c62828; }}
.cmp {{ display: grid; grid-template-columns: 1fr 1fr; gap: 8pt; break-inside: avoid; }}
.shots {{ display: grid; grid-template-columns: 1fr 1fr 1fr; gap: 6pt; break-inside: avoid; }}
.shots figure {{ margin: 0; }}
.shots .img {{ border: 1px solid #ccc; height: 118pt; overflow: hidden; }}
.shots img {{ width: 200%; display: block; }}
figcaption {{ font-size: 8pt; color: #555; margin-top: 2pt; }}
ul {{ margin: 3pt 0 6pt 14pt; padding: 0; }}
.pb {{ break-before: page; }}
</style></head><body>

<h1>Test Sürüşlü Geliştirme ile Öğrenci Sorgulama</h1>
<div class="sub">YZM301 Yazılım Test ve Doğrulama — Ödev 3 · Grup 9 · 19 Aralık 2026</div>
<table class="meta">
<tr><td><b>GitHub deposu</b></td><td><a href="{REPO}">{REPO}</a></td></tr>
<tr><td><b>Üyeler</b></td><td>Metehan Şenyer (230229047), Aslı Sudenur Şahin (240229078), Beyza Nur Ulukuş (240229076), Pınar Erva Gündağ (240229073)</td></tr>
<tr><td><b>Ortam</b></td><td>{header_value(md, "Ortam (son toplu çalıştırma)")}</td></tr>
<tr><td><b>Son test komutu</b></td><td>{header_value(md, "Son test komutu")}</td></tr>
</table>

<h2>1. Uygulama ve ek senaryo</h2>
<p>Uygulama, öğrenci numarasıyla sorgulama yapılan tek sayfalık bir Django prototipidir. <code>/</code> adresindeki form numarayı
<code>GET</code> isteğiyle <code>student_no</code> parametresinde gönderir. View, <code>find_student(STUDENTS, student_no)</code> fonksiyonunu
çağırır; fonksiyon numarayı tam olarak eşleştirir, eşleşmede kaydın kopyasını, aksi hâlde <code>None</code> döndürür.
Kayıt bulunduğunda <code>Öğrenci bulundu.</code> mesajıyla birlikte numara ve adı içeren sonuç kartı gösterilir. Bilinmeyen numarada
<code>Öğrenci bulunamadı.</code>, ilk açılışta ve boş sorguda <code>Öğrenci numarası giriniz.</code> görünür; bu durumlarda sonuç kartı
DOM'da hiç yer almaz. Veritabanı kullanılmaz; dört kurgusal kayıt <code>student_data.py</code> dosyasındadır.</p>
<p><b>Ek senaryo (E1) — boşluklu giriş:</b> Numaranın çevresindeki boşluklar temizlenir; <code>" 20260001 "</code> sorgusu Ada Deniz'i
bulur, yalnız boşluktan oluşan sorgu boş sorgu sayılır. Davranış iki birim ve iki görünüm testiyle tanımlandı; RED commit'inde
4 testten 3'ü başarısızdı, <code>student_search.py</code> ve <code>views.py</code> dosyalarına <code>.strip()</code> eklenince hepsi geçti.</p>
<p><b>Test düzeyleri:</b> 8 birim testi (<code>tests/test_student_search.py</code>), 11 görünüm testi
(<code>tests/test_views.py</code>, pytest-django test istemcisi) ve 4 Selenium tarayıcı testi (<code>tests/test_functional.py</code>).
Tarayıcı akışlarından biri ilk açılıştan başarılı aramaya geçişi (S2), diğeri aynı oturumdaki ardışık sorguları (S7) sınar.
Her Selenium testi kendi tarayıcısını açıp kapattığı için testler birbirinden bağımsızdır.</p>

<h2>2. Senaryolar, testler ve son durum</h2>
<div class="t1">{t["1. Senaryolar, testler ve son durum"]}</div>

<h2>3. İki RED–GREEN döngüsü</h2>
<div class="t2">{t["2. İki RED–GREEN döngüsü"]}</div>

<h3>RED–GREEN karşılaştırması: S1 (görünüm ve Selenium testleri)</h3>
<div class="cmp">
<div><b class="fail">RED — 596f272</b><pre>{test_lines("s1_red")}</pre></div>
<div><b class="pass">GREEN — 437d7a1</b><pre>{test_lines("s1_green")}</pre></div>
</div>
<h3>RED–GREEN karşılaştırması: S2 (birim testi)</h3>
<div class="cmp">
<div><b class="fail">RED — b40df4b</b><pre>{test_lines("s2_red")}</pre></div>
<div><b class="pass">GREEN — 8fe7c9a</b><pre>{test_lines("s2_green")}</pre></div>
</div>
<p style="font-size:8pt;color:#555">Çıktılar, ilgili commit'ler ayrı bir çalışma ağacında yeniden kurularak
<code>python -m pytest -v</code> ile üretilmiştir; tam çıktılar <code>rapor/kanit/</code> klasöründedir.</p>

<h2 class="pb">4. Üyeler, GitHub hesapları ve katkılar</h2>
<div class="t3">{t["3. Üyeler, GitHub hesapları ve katkılar"]}</div>
<p>Görev dağılımı sıralıdır: Üye 1 depoyu kurup S1'i ve sonradan S7'yi, Üye 2 S2–S3'ü, Üye 3 S4–S5'i, Üye 4 S6, S8 ve E1'i
geliştirdi. Üye 2, 3 ve 4 tabloda belirtildiği gibi bir önceki üyenin commit'lerini inceledi; Üye 1 son toplu test
çalıştırmasını ve raporu hazırladı.</p>

<h2>5. Uygulama görüntüleri</h2>
<div class="shots">
<figure><div class="img"><img src="kanit/ekran_ilk_acilis.png"></div><figcaption>İlk açılış (S1): form ve yönlendirme mesajı, kart yok.</figcaption></figure>
<figure><div class="img"><img src="kanit/ekran_bulundu.png"></div><figcaption><code>20260001</code> (S2): Ada Deniz sonuç kartı.</figcaption></figure>
<figure><div class="img"><img src="kanit/ekran_bulunamadi.png"></div><figcaption><code>99999999</code> (S4): bulunamadı mesajı, kart yok.</figcaption></figure>
</div>

<h2>6. Son toplu test çıktısı</h2>
<p>Sunucu <code>python manage.py runserver 127.0.0.1:8000</code> ile açıkken çalıştırılan <code>python -m pytest -v</code> çıktısı:</p>
<pre>{final_txt}</pre>
</body></html>
"""
(root / "rapor" / "rapor.html").write_text(page, encoding="utf-8")
print("rapor.html yazıldı")
