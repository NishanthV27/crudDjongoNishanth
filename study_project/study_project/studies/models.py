from django.db import models

PHASE_CHOICES = [
    ('Phase I', 'Phase I'),
    ('Phase II', 'Phase II'),
    ('Phase III', 'Phase III'),
    ('Phase IV', 'Phase IV'),
]

class Sponsor(models.Model):
    name = models.CharField(max_length=255, unique=True)

    def __str__(self):
        return self.name

class Study(models.Model):
    # Study ID – auto increment, NOT displayed on form
    study_name = models.CharField(max_length=255)
    study_description = models.TextField(blank=True)
    study_phase = models.CharField(max_length=50, choices=PHASE_CHOICES)
    sponsor = models.ForeignKey(Sponsor, on_delete=models.SET_NULL, null=True, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.study_name
