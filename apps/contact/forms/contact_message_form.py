from django import forms

from apps.contact.models import ContactMessage


class ContactMessageForm(forms.ModelForm):
    class Meta:
        model = ContactMessage
        fields = ["name", "email", "phone", "subject", "message"]
        widgets = {
            "name": forms.TextInput(attrs={"placeholder": "Seu nome"}),
            "email": forms.EmailInput(attrs={"placeholder": "voce@email.com"}),
            "phone": forms.TextInput(attrs={"placeholder": "(83) 9 0000-0000"}),
            "subject": forms.TextInput(attrs={"placeholder": "Ex.: passeio para Picãozinho"}),
            "message": forms.Textarea(attrs={"rows": 4, "placeholder": "Como podemos ajudar?"}),
        }
