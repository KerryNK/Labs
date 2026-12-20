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


class CareerInterestForm(forms.Form):
    name = forms.CharField(max_length=120, strip=True)
    email = forms.EmailField(max_length=254)
    organisation = forms.CharField(max_length=160, strip=True)
    location = forms.CharField(max_length=160, required=False, strip=True)
    referral_source = forms.CharField(max_length=160, required=False, strip=True)
    message = forms.CharField(max_length=10000, strip=True, widget=forms.Textarea)
    portfolio_url = forms.URLField(max_length=500, required=False)
    consent = forms.BooleanField(required=True)
    website = forms.CharField(required=False, widget=forms.HiddenInput)

    def clean(self):
        cleaned_data = super().clean()
        if cleaned_data.get('website'):
            raise forms.ValidationError('Invalid submission.')
        return cleaned_data