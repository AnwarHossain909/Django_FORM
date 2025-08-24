from django.shortcuts import render
from django.http import HttpResponse

def student_form(request):
    if request.method == "POST":
        name = request.POST.get("name")
        roll = request.POST.get("roll")
        return HttpResponse(f"Name: {name}, Roll: {roll}")
    return render(request, "student_form.html")
