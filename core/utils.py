from mailchimp3 import MailChimp
from mailchimp3.mailchimpclient import MailChimpError
from core.models import FailedSubscription

from decouple import config

MAILCHIMP_API_KEY = config('MAILCHIMP_API_KEY')
MAILCHIMP_USERNAME = config('MAILCHIMP_USERNAME')
MAILCHIMP_LIST_ID = config('MAILCHIMP_LIST_ID')


def Ajout_Email_Mailchimp(email):
    """
    Tente d'ajouter un email à l'audience Mailchimp.
    En cas d'échec, l'email et l'erreur sont enregistrés en base.
    """
    client = MailChimp(mc_api=MAILCHIMP_API_KEY, mc_user=MAILCHIMP_USERNAME)
    
    try:
        client.lists.members.create(MAILCHIMP_LIST_ID, {
            'email_address': email,
            'status': 'subscribed',  # Tu peux aussi utiliser 'pending' pour double opt-in
        })
        return True

    except MailChimpError as e:
        # Sauvegarde de l’échec dans la base de données pour pouvoir le gérer plus tard
        FailedSubscription.objects.create(email=email, error=str(e))
        print(f"[Mailchimp Error] {e}")
        return False