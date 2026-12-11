"""find_student için birim testleri."""
# S3 birim testi ilk calistirmada gecti.

from student_data import STUDENTS
from student_search import find_student


def test_s2_find_student_returns_ada_deniz_for_20260001():
    result = find_student(STUDENTS, "20260001")
    assert result == {"student_no": "20260001", "full_name": "Ada Deniz"}

def test_s3_find_student_returns_ege_kaya_for_20260002():
    result = find_student(STUDENTS, "20260002")
    assert result == {"student_no": "20260002", "full_name": "Ege Kaya"}


def test_s4_unknown_student_no_returns_none():
    # Listede olmayan bir numara arandığında kayıt dönmemeli.
    assert find_student(STUDENTS, "99999999") is None


def test_s5_partial_student_no_returns_none():
    # "2026" tüm numaraların başında geçse de tam numara değildir.
    assert find_student(STUDENTS, "2026") is None


def test_s6_empty_student_no_returns_none():
    # Boş arama hiçbir kayıtla eşleşmemeli.
    assert find_student(STUDENTS, "") is None
