from pathlib import Path

from django import forms
from django.forms import ModelForm

from .models import Job

TAILLE_MAX_AUDIO = 50 * 1024 * 1024  # 50 Mo


class JobForm(ModelForm):
    class Meta:
        model = Job
        fields = ["audio", "tonalite"]
        labels = {"audio": "Fichier audio (WAV)", "tonalite": "Tonalité"}

    def clean_audio(self):
        audio = self.cleaned_data["audio"]
        allowed_extensions = {".wav"}
        if Path(audio.name).suffix.lower() not in allowed_extensions:
            raise forms.ValidationError("Seuls les fichiers WAV sont acceptés.")
        if audio.size > TAILLE_MAX_AUDIO:
            raise forms.ValidationError(
                "Le fichier dépasse la taille maximale de 50 Mo."
            )
        return audio
