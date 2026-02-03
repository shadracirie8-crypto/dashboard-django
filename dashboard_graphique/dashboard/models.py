from django.db import models

class Statistique(models.Model):
    mois = models.CharField(max_length=20)  # supprime unique
    ventes = models.IntegerField()
    visiteurs = models.IntegerField()
    satisfaction = models.IntegerField()
    categorie = models.CharField(max_length=50)  # supprime unique
    
    class Meta:
        unique_together = ('mois', 'categorie')  # un seul enregistrement par mois et catégorie

    def __str__(self):
        return f"{self.mois} - {self.categorie} | Ventes: {self.ventes}, Visiteurs: {self.visiteurs}, Satisfaction: {self.satisfaction}"
