from django.db import models
from django.contrib.auth.models import User # زيدي هاد السطر لفوق

class Categorie(models.Model):
    libelle = models.CharField(max_length=100)
    
    def __str__(self):
        return self.libelle

class Livre(models.Model):
    ETAT_CHOICES = [
        ('neuf', 'Neuf'),
        ('bon', 'Bon état'),
        ('use', 'Usé'),
    ]
    titre = models.CharField(max_length=200)
    prix = models.DecimalField(max_digits=10, decimal_places=2)
    etat = models.CharField(max_length=10, choices=ETAT_CHOICES)
    image = models.ImageField(upload_to='livres/', null=True, blank=True)
    is_vendu = models.BooleanField(default=False)
    
    vendeur = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)
    telephone = models.CharField(max_length=20, null=True, blank=True, help_text="Ex: +212600000000")
    disponible = models.BooleanField(default=True) 
    
    categorie = models.ForeignKey(Categorie, on_delete=models.CASCADE)

    def __str__(self):
        return self.titre
    