"""Görünüm (web) testleri: tarayıcı açmadan Django yanıtlarını denetler.

S1'in başlık testi hazır verilmiştir; diğer kontroller ve sonraki senaryoların
testleri bu dosyaya eklenir.
"""
# S3 web gorunum testi ilk calistirmada gecti.

from html.parser import HTMLParser


class _ElementCollector(HTMLParser):
    """Yanıttaki etiketleri öznitelikleri ve metinleriyle toplar."""

    def __init__(self):
        super().__init__()
        self.elements = []
        self._open = []

    def handle_starttag(self, tag, attrs):
        element = {"tag": tag, "attrs": dict(attrs), "text": ""}
        self.elements.append(element)
        if tag not in ("input", "meta", "br", "img", "link"):
            self._open.append(element)

    def handle_endtag(self, tag):
        for index in range(len(self._open) - 1, -1, -1):
            if self._open[index]["tag"] == tag:
                del self._open[index:]
                break

    def handle_data(self, data):
        for element in self._open:
            element["text"] += data


def parse_page(response):
    collector = _ElementCollector()
    collector.feed(response.content.decode("utf-8"))
    return collector.elements


def find_by_id(elements, element_id):
    matches = [e for e in elements if e["attrs"].get("id") == element_id]
    return matches[0] if matches else None


def test_s1_page_heading(client):
    response = client.get("/")

    assert response.status_code == 200
    assert "Öğrenci Sorgulama" in response.content.decode("utf-8")


def test_s1_page_has_get_search_form(client):
    response = client.get("/")
    elements = parse_page(response)

    forms = [e for e in elements if e["tag"] == "form"]
    assert len(forms) == 1
    assert forms[0]["attrs"].get("method", "get").lower() == "get"
    assert forms[0]["attrs"].get("action", "/") in ("", "/")


def test_s1_page_has_student_no_input_and_search_button(client):
    response = client.get("/")
    elements = parse_page(response)

    student_no_input = find_by_id(elements, "student-no")
    assert student_no_input is not None
    assert student_no_input["tag"] == "input"
    assert student_no_input["attrs"].get("name") == "student_no"
    assert student_no_input["attrs"].get("type") == "text"
    assert "required" not in student_no_input["attrs"]

    search_button = find_by_id(elements, "search-button")
    assert search_button is not None
    assert search_button["tag"] in ("button", "input")


def test_s1_page_shows_enter_number_message(client):
    response = client.get("/")
    elements = parse_page(response)

    message = find_by_id(elements, "search-message")
    assert message is not None
    assert message["text"].strip() == "Öğrenci numarası giriniz."


def test_s1_page_has_no_result_card(client):
    response = client.get("/")
    elements = parse_page(response)

    assert response.status_code == 200
    assert find_by_id(elements, "student-result") is None
    assert find_by_id(elements, "result-student-no") is None
    assert find_by_id(elements, "result-full-name") is None

def test_s2_search_20260001_shows_ada_deniz_result_card(client):
    response = client.get("/", {"student_no": "20260001"})
    elements = parse_page(response)

    assert response.status_code == 200

    message = find_by_id(elements, "search-message")
    assert message is not None
    assert message["text"].strip() == "Öğrenci bulundu."

    result_card = find_by_id(elements, "student-result")
    assert result_card is not None

    result_no = find_by_id(elements, "result-student-no")
    assert result_no is not None
    assert result_no["text"].strip() == "20260001"

    result_name = find_by_id(elements, "result-full-name")
    assert result_name is not None
    assert result_name["text"].strip() == "Ada Deniz"

def test_s3_search_20260002_shows_ege_kaya_result_card(client):
    response = client.get("/", {"student_no": "20260002"})
    elements = parse_page(response)

    assert response.status_code == 200

    message = find_by_id(elements, "search-message")
    assert message is not None
    assert message["text"].strip() == "Öğrenci bulundu."

    result_card = find_by_id(elements, "student-result")
    assert result_card is not None

    result_no = find_by_id(elements, "result-student-no")
    assert result_no is not None
    assert result_no["text"].strip() == "20260002"

    result_name = find_by_id(elements, "result-full-name")
    assert result_name is not None
    assert result_name["text"].strip() == "Ege Kaya"


def test_s4_unknown_student_shows_not_found_message_without_result_card(client):
    response = client.get("/", {"student_no": "99999999"})
    elements = parse_page(response)

    assert response.status_code == 200

    message = find_by_id(elements, "search-message")
    assert message is not None
    assert message["text"].strip() == "Öğrenci bulunamadı."

    # Sonuç kartı gizlenmiş değil, HTML'de hiç bulunmamalı.
    assert find_by_id(elements, "student-result") is None
    assert find_by_id(elements, "result-student-no") is None
    assert find_by_id(elements, "result-full-name") is None


def test_s6_empty_search_shows_enter_number_message_without_result_card(client):
    response = client.get("/", {"student_no": ""})
    elements = parse_page(response)

    assert response.status_code == 200

    message = find_by_id(elements, "search-message")
    assert message is not None
    assert message["text"].strip() == "Öğrenci numarası giriniz."

    assert find_by_id(elements, "student-result") is None
    assert find_by_id(elements, "result-student-no") is None
    assert find_by_id(elements, "result-full-name") is None


def test_e1_search_with_surrounding_spaces_shows_ada_deniz(client):
    response = client.get("/", {"student_no": " 20260001 "})
    elements = parse_page(response)

    assert response.status_code == 200

    message = find_by_id(elements, "search-message")
    assert message is not None
    assert message["text"].strip() == "Öğrenci bulundu."

    result_no = find_by_id(elements, "result-student-no")
    assert result_no is not None
    assert result_no["text"].strip() == "20260001"

    result_name = find_by_id(elements, "result-full-name")
    assert result_name is not None
    assert result_name["text"].strip() == "Ada Deniz"


def test_e1_only_spaces_search_is_treated_as_empty(client):
    response = client.get("/", {"student_no": "   "})
    elements = parse_page(response)

    assert response.status_code == 200

    message = find_by_id(elements, "search-message")
    assert message is not None
    assert message["text"].strip() == "Öğrenci numarası giriniz."

    assert find_by_id(elements, "student-result") is None
