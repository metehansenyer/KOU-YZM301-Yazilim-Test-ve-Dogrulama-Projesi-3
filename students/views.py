from django.shortcuts import render

from student_data import STUDENTS
from student_search import find_student


ENTER_NUMBER_MESSAGE = "Öğrenci numarası giriniz."
FOUND_MESSAGE = "Öğrenci bulundu."
NOT_FOUND_MESSAGE = "Öğrenci bulunamadı."


def search(request):
    """Öğrenci sorgulama sayfasını gösterir."""
    student_no = request.GET.get("student_no", "").strip()
    student = None
    message = ENTER_NUMBER_MESSAGE

    if student_no:
        student = find_student(STUDENTS, student_no)
        if student is not None:
            message = FOUND_MESSAGE
        else:
            message = NOT_FOUND_MESSAGE

    context = {
        "student_no": student_no,
        "student": student,
        "message": message,
    }
    return render(request, "students/search.html", context)
