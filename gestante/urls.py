from django.urls import path

from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("exames/", views.exams_list, name="exams_list"),
    path("diario/", views.diary_list, name="diary_list"),
    path("midia/", views.media_gallery, name="media_gallery"),
    path("contatos/", views.contacts_list, name="contacts_list"),
]
