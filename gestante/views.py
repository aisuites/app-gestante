from django.shortcuts import render

from .models import Exam


def home(request):
    context = {
        "user_name": "Gestante",
        "gestational_week": 24,
        "edd_date": "17/10/2025",
    }
    return render(request, "gestante/home.html", context)

def exams_list(request):
    exams = Exam.objects.all().order_by("-exam_date")[:20]
    return render(request, "gestante/exams.html", {"exams": exams})


def diary_list(request):
    entries = []
    return render(request, "gestante/diary.html", {"entries": entries})


def media_gallery(request):
    media = []
    return render(request, "gestante/media.html", {"media": media})


def contacts_list(request):
    contacts = []
    return render(request, "gestante/contacts.html", {"contacts": contacts})
