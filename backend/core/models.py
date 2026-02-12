from pyexpat import model
from django.db import models

# Create your reusable models for timestamp.
class TimetampModel(models.Model):

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class meta:
        abstract = True