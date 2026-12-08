from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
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


def inscription(request):
    if request.user.is_authenticated:
        return redirect("accueil")
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("accueil")
    else:
        form = UserCreationForm()
    return render(request, "comptes/inscription.html", {"form": form})
