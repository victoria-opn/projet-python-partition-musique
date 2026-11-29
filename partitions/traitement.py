import sys

from django.conf import settings
from django.core.files import File
from django.utils import timezone

from .models import Statut

sys.path.append(str(settings.BASE_DIR / "partie_technique"))

from main import main_recup_notes  # noqa: E402


def lancer_traitement(job):
    job.statut = Statut.EN_COURS
    job.save()
    try:
        chemin_pdf = main_recup_notes(job.audio.path, job.tonalite)

        with open(chemin_pdf, "rb") as f:
            job.pdf.save(f"{job.id}.pdf", File(f))

        job.statut = Statut.TERMINE
        job.date_fin = timezone.now()
        job.save()
    except Exception as erreur:
        job.statut = Statut.ERREUR
        job.message_erreur = str(erreur)
        job.date_fin = timezone.now()
        job.save()