from django import forms


class ContactForm(forms.Form):
    ROLE_CHOICES = [
        ('Investor', 'An investor'),
        ('Collaborator', 'A potential collaborator'),
        ('Client', 'A prospective client'),
        ('Talent', 'A talent / researcher'),
        ('Media', 'Press / media'),
        ('Other', 'Other'),
    ]

    name = forms.CharField(max_length=120)
    email = forms.EmailField(max_length=254)
    role = forms.ChoiceField(choices=ROLE_CHOICES)
    message = forms.CharField(max_length=10000)