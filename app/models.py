from django.db import models
from django.contrib.auth.models import User
from django.urls import reverse

class Produit(models.Model):
    titre = models.CharField(max_length=100)
    description = models.TextField()
    quantite = models.IntegerField()
    disponible = models.BooleanField(default=True)
    proprietaire = models.ForeignKey(User, on_delete=models.CASCADE)

    def __str__(self):
        return self.titre

    def get_absolute_url(self):
        return reverse('produit_detail', kwargs={'pk': self.pk})