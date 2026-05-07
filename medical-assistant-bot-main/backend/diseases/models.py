from django.db import models

# Create your models here.
class Symptoms(models.Model):
    name = models.CharField(max_length=255)
    
    def __str__(self):
        return self.name
    
class Diseases(models.Model):
    name = models.CharField(max_length=255)
    description = models.TextField()
    
    def __str__(self):
        return self.name
    
class DiseaseSymptoms(models.Model):
    diseases = models.ForeignKey(Diseases, on_delete=models.CASCADE)
    symptoms = models.ForeignKey(Symptoms, on_delete=models.CASCADE)
    weight  = models.FloatField(default=1.0)