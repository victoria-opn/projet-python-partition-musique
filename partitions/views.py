from django.contrib.auth.decorators import login_required
from django.http import FileResponse
from django.shortcuts import get_object_or_404, redirect, render

from .forms import JobForm
from .models import Job, Statut
from .tasks import traiter_job


@login_required
def statut_job(request, job_id):
    job = get_object_or_404(Job, pk=job_id, utilisateur=request.user)
    return render(request, "partitions/_statut.html", {"job": job})


@login_required
def telecharger_pdf(request, job_id):
    job = get_object_or_404(
        Job, pk=job_id, utilisateur=request.user, statut=Statut.TERMINE
    )
    return FileResponse(
        job.pdf.open("rb"),
        as_attachment=True,
        filename=f"partition_{job.tonalite}.pdf",
    )


@login_required
def nouveau_job(request):
    if request.method == "POST":
        form = JobForm(request.POST, request.FILES)
        if form.is_valid():
            job = form.save(commit=False)
            job.utilisateur = request.user
            job.save()
            traiter_job.delay(str(job.id))
            return redirect("detail_job", job_id=job.id)
    else:
        form = JobForm()
    return render(request, "partitions/nouveau_job.html", {"form": form})


@login_required
def detail_job(request, job_id):
    job = get_object_or_404(Job, pk=job_id, utilisateur=request.user)
    return render(request, "partitions/detail_job.html", {"job": job})
