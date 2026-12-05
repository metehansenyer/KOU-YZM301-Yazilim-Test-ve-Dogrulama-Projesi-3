from django.shortcuts import render


ENTER_NUMBER_MESSAGE = "Öğrenci numarası giriniz."


def search(request):
    """Öğrenci sorgulama sayfasını gösterir."""
    context = {"message": ENTER_NUMBER_MESSAGE}
    return render(request, "students/search.html", context)
