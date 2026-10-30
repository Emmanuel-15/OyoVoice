from django.db import models

class Achievement(models.Model):

    STATUS_CHOICES = [
        ("completed", "Completed"),
        ("ongoing", "Ongoing"),
        ("announced", "Announced"),
        ("other", "Other / Unverified"),
    ]

    CATEGORY_CHOICES=[
        ("infrastructure_economy", "Infrastructure & Economy"),
        ("education", "Education"),
        ("healthcare", "Healthcare"),
        ("security_social", "Security & Social Development"),
    ]

    title=models.CharField(max_length=200)

    summary=models.CharField(max_length=500)

    description=models.TextField()

    category=models.CharField(
        max_length=50,
        choices=CATEGORY_CHOICES,
        default="infrastructure_economy"
    )

    status=models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="other"
    )

    date=models.DateField(
        null=True,
        blank=True
    )

    source_url = models.URLField(blank=True) #source_url	Link to evidence supporting the claim

    image_url = models.URLField(blank=True)
    
    image_source_url = models.URLField(blank=True)
    audio_file = models.FileField(
        upload_to="audio/",
        blank=True,
    ) #audio_file	Path to an uploaded MP3 narration

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
