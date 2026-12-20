from django import forms


class ContactForm(forms.Form):
    INQUIRY_CHOICES = [
        ('launch', 'Product launch updates'),
        ('demo', 'Demo request'),
        ('partnership', 'Partnership'),
        ('media', 'Media / press'),
        ('general', 'General inquiry'),
        ('career', 'Career interest'),
    ]

    name = forms.CharField(max_length=120)
    email = forms.EmailField(max_length=254)
    organisation = forms.CharField(max_length=160, required=False)
    inquiry_type = forms.ChoiceField(choices=INQUIRY_CHOICES)
    message = forms.CharField(max_length=10000, widget=forms.Textarea)
    referral_source = forms.CharField(max_length=160, required=False)