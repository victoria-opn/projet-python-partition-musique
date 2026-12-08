import os
from unittest.mock import patch

from django.contrib.auth.models import User
from django.core.management import call_command
from django.core.management.base import CommandError
from django.test import RequestFactory, TestCase
from django.urls import reverse
from django.views.defaults import server_error


class PagesTests(TestCase):
    def test_page_404_personnalisee(self):
        with self.settings(DEBUG=False):
            response = self.client.get("/page-introuvable/")

        self.assertContains(response, "Cette page n’existe pas", status_code=404)
        self.assertContains(response, "404", status_code=404)

    def test_page_500_personnalisee(self):
        response = server_error(RequestFactory().get("/"))

        self.assertEqual(response.status_code, 500)
        self.assertContains(
            response, "Le serveur a rencontré un problème", status_code=500
        )
        self.assertContains(response, "500", status_code=500)

    def test_accueil_affiche_formulaire_de_depot(self):
        utilisateur = User.objects.create_user(
            username="musicien", password="test-password-123"
        )
        self.client.force_login(utilisateur)

        response = self.client.get(reverse("accueil"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'enctype="multipart/form-data"')

    def test_accueil_redirige_vers_connexion_si_deconnecte(self):
        response = self.client.get(reverse("accueil"))

        self.assertRedirects(
            response,
            f"{reverse('connexion')}?next={reverse('accueil')}",
        )

    def test_connexion_et_deconnexion(self):
        utilisateur = User(username="musicien")
        utilisateur.set_password("test-password-123")
        utilisateur.save()

        response = self.client.post(
            reverse("connexion"),
            {"username": "musicien", "password": "test-password-123"},
        )

        self.assertRedirects(response, reverse("accueil"))
        self.assertIn("_auth_user_id", self.client.session)

        response = self.client.post(reverse("deconnexion"))

        self.assertRedirects(response, reverse("connexion"))
        self.assertNotIn("_auth_user_id", self.client.session)


class DefaultSuperuserCommandTests(TestCase):
    @patch.dict(
        os.environ,
        {
            "DJANGO_SUPERUSER_USERNAME": "admin",
            "DJANGO_SUPERUSER_PASSWORD": "secure-test-password",
        },
    )
    def test_cree_le_superutilisateur_configure(self):
        call_command("create_default_superuser")

        admin = User.objects.get(username="admin")
        self.assertTrue(admin.is_superuser)
        self.assertTrue(admin.check_password("secure-test-password"))

    @patch.dict(
        os.environ,
        {
            "DJANGO_SUPERUSER_USERNAME": "admin",
            "DJANGO_SUPERUSER_PASSWORD": "secure-test-password",
        },
    )
    def test_ne_recree_pas_un_superutilisateur_existant(self):
        User.objects.create_superuser(
            username="admin",
            email="",
            password="existing-password",
        )

        call_command("create_default_superuser")
