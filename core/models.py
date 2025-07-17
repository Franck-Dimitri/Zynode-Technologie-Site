from django.db import models

# Create your models here.


# newsletter/models.py
class NewsletterSubscriber(models.Model):
    
    email = models.EmailField(unique=True)
    subscribed_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.email
    


   

class DemandeDevis(models.Model):
    nom = models.CharField(max_length=100)
    email = models.EmailField()
    service = models.CharField(max_length=100)
    message = models.TextField()
    date_envoi = models.DateTimeField(auto_now_add=True)
  
    def __str__(self):
        return f"Nom: {self.nom} | Email: {self.email} | Service: {self.service} | Message: {self.message} | Envoyé le: {self.date_envoi.strftime('%d/%m/%Y %H:%M')}"


class FailedSubscription(models.Model):
    email = models.EmailField()
    error = models.TextField()
    date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.email} - {self.date.strftime('%Y-%m-%d %H:%M')}"
    

class simuler_devis(models.Model):
    nom = models.CharField(max_length=100)
    email = models.CharField(max_length=100)
    service = models.CharField(max_length=100)



    