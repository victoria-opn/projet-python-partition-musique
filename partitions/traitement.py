import sys

from asgiref.sync import async_to_sync
from channels.layers import get_channel_layer
from django.conf import settings
from django.core.files import File
from django.template.loader import render_to_string
from django.utils import timezone

from .models import Statut

sys.path.append(str(settings.BASE_DIR / "partie_technique"))

from main import main_recup_notes


def lancer_traitement(job):
    job.statut = Statut.EN_COURS
    job.save()

    def signaler(avancement, total):
        pourcentage = int(avancement * 100 / total)
        if pourcentage != job.progression:
            job.progression = pourcentage
            job.save(update_fields=["progression"])

    try:
        chemin_pdf = main_recup_notes(job.audio.path, job.tonalite, signaler=signaler)

        with open(chemin_pdf, "rb") as f:
            job.pdf.save(f"{job.id}.pdf", File(f))

        job.statut = Statut.TERMINE
        job.progression = 100
        job.date_fin = timezone.now()
        job.save()
    except Exception as erreur:
        job.statut = Statut.ERREUR
        job.message_erreur = str(erreur)
        job.date_fin = timezone.now()
        job.save()

    html = render_to_string("partitions/_notification.html", {"job": job})
    async_to_sync(get_channel_layer().group_send)(
        f"user_{job.utilisateur_id}",
        {"type": "notify", "html": html},
    )
