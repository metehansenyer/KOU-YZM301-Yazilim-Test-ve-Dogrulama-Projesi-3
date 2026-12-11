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


def test_s8_search_does_not_modify_list_and_repeats_same_result():
    students = [dict(student) for student in STUDENTS]
    snapshot = [dict(student) for student in students]
    original_ids = [id(student) for student in students]

    first = find_student(students, "20260002")
    second = find_student(students, "20260002")

    # Aynı arama iki kez yapılınca aynı sonuç gelmeli.
    assert first == second == {"student_no": "20260002", "full_name": "Ege Kaya"}
    # Liste, kayıtlar ve sıra değişmemeli.
    assert students == snapshot
    assert [id(student) for student in students] == original_ids

    # Dönen kaydı değiştirmek kaynak listeyi bozmamalı.
    first["full_name"] = "Değiştirildi"
    assert students == snapshot
    assert find_student(students, "20260002") == second


def test_e1_student_no_with_surrounding_spaces_finds_student():
    # Numaranın çevresindeki boşluklar temizlenip arama yapılmalı.
    result = find_student(STUDENTS, " 20260001 ")
    assert result == {"student_no": "20260001", "full_name": "Ada Deniz"}


def test_e1_only_spaces_is_treated_as_empty_search():
    assert find_student(STUDENTS, "   ") is None
