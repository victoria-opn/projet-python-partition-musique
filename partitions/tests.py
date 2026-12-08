import tempfile
from unittest.mock import patch

from django.contrib.auth.models import User
from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import TestCase, override_settings
from django.urls import reverse

from .forms import TAILLE_MAX_AUDIO
from .models import Job


@override_settings(MEDIA_ROOT=tempfile.mkdtemp())
class JobTests(TestCase):
    def setUp(self):
        self.utilisateur = User.objects.create_user(
            username="musicien", password="test-password-123"
        )
        self.client.force_login(self.utilisateur)

    @patch("partitions.views.traiter_job")
    def test_depot_wav_cree_un_job(self, faux_traiter_job):
        fichier = SimpleUploadedFile(
            "test.wav", b"faux contenu", content_type="audio/wav"
        )

        response = self.client.post(
            reverse("nouveau_job"), {"audio": fichier, "tonalite": "g"}
        )

        self.assertEqual(Job.objects.count(), 1)
        job = Job.objects.get()
        self.assertEqual(job.utilisateur, self.utilisateur)
        self.assertRedirects(response, reverse("detail_job", args=[job.id]))
        faux_traiter_job.delay.assert_called_once()

    @patch("partitions.views.traiter_job")
    def test_depot_mp3_refuse(self, faux_traiter_job):
        fichier = SimpleUploadedFile(
            "test.mp3", b"faux contenu", content_type="audio/mpeg"
        )

        response = self.client.post(
            reverse("nouveau_job"), {"audio": fichier, "tonalite": "g"}
        )

        self.assertEqual(Job.objects.count(), 0)
        self.assertContains(response, "Seuls les fichiers WAV sont acceptés.")
        faux_traiter_job.delay.assert_not_called()

    def test_job_d_un_autre_utilisateur_renvoie_404(self):
        pirate = User.objects.create_user(
            username="pirate", password="test-password-123"
        )
        job = Job.objects.create(
            utilisateur=pirate, audio="audios/test.wav", tonalite="g"
        )

        for nom_url in ["detail_job", "statut_job", "telecharger_pdf"]:
            response = self.client.get(reverse(nom_url, args=[job.id]))
            self.assertEqual(response.status_code, 404, nom_url)

    def test_telechargement_impossible_si_pas_termine(self):
        job = Job.objects.create(
            utilisateur=self.utilisateur, audio="audios/test.wav", tonalite="g"
        )

        response = self.client.get(reverse("telecharger_pdf", args=[job.id]))

        self.assertEqual(response.status_code, 404)

    @patch("partitions.views.traiter_job")
    def test_depot_trop_gros_refuse(self, faux_traiter_job):
        contenu = b"0" * (TAILLE_MAX_AUDIO + 1)
        fichier = SimpleUploadedFile("test.wav", contenu, content_type="audio/wav")

        response = self.client.post(
            reverse("nouveau_job"), {"audio": fichier, "tonalite": "g"}
        )

        self.assertEqual(Job.objects.count(), 0)
        self.assertContains(response, "Le fichier dépasse la taille maximale de 50 Mo.")
        faux_traiter_job.delay.assert_not_called()
