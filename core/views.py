# Create your views here.

from django.shortcuts import render # type: ignore
from django.core.mail import send_mail
from django.contrib import messages
from django.shortcuts import render, redirect
from .models import NewsletterSubscriber, DemandeDevis, FailedSubscription
from .utils import Ajout_Email_Mailchimp
from .forms import DemandeDevisForm

from django.views.decorators.cache import cache_page

import os




def home(request):
    return render(request, 'home.html')

def dev_web(request):
    return render(request, 'dev_web.html')

def dev_mobile(request):
    return render(request, 'dev_mobile.html')

def dev_web(request):
    return render(request, 'dev_web.html')

def dev_web(request):
    return render(request, 'dev_web.html')

def simuler_devis_test(request):
    return render(request, 'simuler_devis_test.html')



# met en cache pendant 15 minutes
def acceuil(request):
        # 🔹 2. Formulaire de newsletter
        
        if request.method == 'POST':
            # === Formulaire Newsletter ===
            if 'newsletter_submit' in request.POST:
                email = request.POST.get('email')

                if NewsletterSubscriber.objects.filter(email=email).exists():
                    messages.info(request, "Vous êtes déjà inscrit.",  extra_tags='newsletter_submit')
                else:
                    success = Ajout_Email_Mailchimp(email)
                    if success:
                        NewsletterSubscriber.objects.create(email=email)
                        messages.success(request, "Merci pour votre inscription !",  extra_tags='newsletter_submit')
                    else:
                        messages.warning(request, "Erreur de connexion. Réessayez plus tard.",  extra_tags='newsletter_submit')

                return redirect('/acceuil/#newsletter')
            
        # === Formulaire Newsletter footer ===
        if request.method == 'POST':
            if 'newsletter_footer' in request.POST:
                email = request.POST.get('email')

                if NewsletterSubscriber.objects.filter(email=email).exists():
                    messages.info(request, "Vous êtes déjà inscrit.",  extra_tags='newsletter_footer')
                else:
                    success = Ajout_Email_Mailchimp(email)
                    if success:
                        NewsletterSubscriber.objects.create(email=email)
                        messages.success(request, "Merci pour votre inscription !",  extra_tags='newsletter_footer')
                    else:
                        messages.warning(request, "Erreur de connexion. Réessayez plus tard.",  extra_tags='newsletter_footer')

                return redirect('/acceuil/#footer')    
        
        if request.method == 'POST':
            if 'devis_submit' in request.POST:
                form = DemandeDevisForm(request.POST)
                if form.is_valid():
                    form.save()
                    messages.success(request, "Votre demande a été envoyée.",  extra_tags='devis_submit')
                else:
                    messages.error(request, "Formulaire invalide. Vérifiez vos champs.",  extra_tags='devis_submit')
                
            return redirect('/acceuil/#contact')

        form = DemandeDevisForm()
        return render(request, 'acceuil.html', {'devis_form': form})

def contact(request):
    return render(request, 'contact.html')
