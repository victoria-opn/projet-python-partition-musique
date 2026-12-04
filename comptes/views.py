from django.contrib.auth import logout
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render

from partitions.forms import JobForm


@login_required
def accueil(request):
    return render(request, "comptes/accueil.html", {"form": JobForm()})


@login_required
def historique(request):
    jobs = request.user.jobs.all()
    return render(request, "comptes/historique.html", {"jobs": jobs})


def deconnexion(request):
    if request.method != "POST":
        return redirect("connexion")
    logout(request)
    return redirect("connexion")