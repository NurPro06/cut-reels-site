from django.contrib import admin
from django.urls import path

from leads import views

admin.site.site_header = "CUT — заявки с сайта"
admin.site.site_title = "CUT админка"
admin.site.index_title = "Управление заявками"

urlpatterns = [
    path("", views.index, name="index"),
    path("api/zayavka/", views.create_lead, name="create_lead"),
    path("admin/", admin.site.urls),
]
