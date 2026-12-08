from celery import shared_task

from .models import Job
from .traitement import lancer_traitement


@shared_task
def traiter_job(job_id):
    job = Job.objects.get(pk=job_id)
    lancer_traitement(job)
