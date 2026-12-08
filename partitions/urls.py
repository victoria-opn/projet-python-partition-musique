from django.urls import path

from . import views

urlpatterns = [
    path("jobs/nouveau/", views.nouveau_job, name="nouveau_job"),
    path("jobs/<uuid:job_id>/", views.detail_job, name="detail_job"),
    path(
        "jobs/<uuid:job_id>/telecharger/", views.telecharger_pdf, name="telecharger_pdf"
    ),
    path("jobs/<uuid:job_id>/statut/", views.statut_job, name="statut_job"),
]
