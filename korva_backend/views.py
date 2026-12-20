import logging

from django.conf import settings
from django.contrib import messages
from django.core.cache import cache
from django.core.mail import EmailMessage
from django.shortcuts import redirect, render
from django.utils.html import strip_tags
from django.views.decorators.http import require_http_methods

from library.forms import CareerInterestForm, ContactForm
from library.models import Inquiry

logger = logging.getLogger(__name__)


@require_http_methods(['GET', 'POST'])
def home(request):
    form = ContactForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        data = form.cleaned_data
        inquiry = Inquiry.objects.create(
            full_name=data['name'],
            email=data['email'],
            organisation=data['organisation'],
            inquiry_type=data['inquiry_type'],
            message=data['message'],
            referral_source=data['referral_source'],
        )

        try:
            EmailMessage(
                subject=f"Korva Labs inquiry: {dict(Inquiry.INQUIRY_TYPE_CHOICES)[inquiry.inquiry_type]}",
                body=(
                    f"Name: {inquiry.full_name}\n"
                    f"Email: {inquiry.email}\n"
                    f"Organisation: {inquiry.organisation or 'Not provided'}\n"
                    f"Inquiry type: {dict(Inquiry.INQUIRY_TYPE_CHOICES)[inquiry.inquiry_type]}\n"
                    f"How did you hear about us: {inquiry.referral_source or 'Not provided'}\n\n"
                    f"{inquiry.message}"
                ),
                from_email=settings.DEFAULT_FROM_EMAIL,
                to=[settings.CONTACT_EMAIL],
                reply_to=[inquiry.email],
            ).send()

            EmailMessage(
                subject='We received your Korva Labs inquiry',
                body=(
                    f"Hi {inquiry.full_name},\n\n"
                    "Thank you for contacting Korva Labs. We have received your inquiry and will respond soon.\n\n"
                    "Korva Labs"
                ),
                from_email=settings.DEFAULT_FROM_EMAIL,
                to=[inquiry.email],
            ).send()
        except Exception:
            logger.exception('Could not send a Korva Labs inquiry email.')
            messages.warning(request, 'Your inquiry was saved. Email confirmation may be delayed.')
        else:
            messages.success(request, 'Thank you for your message. We will be in touch soon.')

        response = redirect('home')
        response['Location'] += '#contact'
        return response

    if request.method == 'POST':
        messages.error(request, 'Please check the form and provide valid contact details.')

    return render(request, 'index.html', {'contact_form': form})


@require_http_methods(['GET', 'POST'])
def careers(request):
    form = CareerInterestForm(request.POST or None)
    if request.method == 'POST':
        ip_address = request.META.get('REMOTE_ADDR', 'unknown')
        rate_key = f'careers-submit:{ip_address}'
        recent_submissions = cache.get(rate_key, 0)

        if recent_submissions >= 5:
            messages.error(request, 'Too many submissions. Please try again later.')
            return redirect('careers')

        if form.is_valid():
            data = form.cleaned_data

            def safe(value):
                return strip_tags(str(value or '')).strip()

            inquiry = Inquiry.objects.create(
                full_name=safe(data['name'])[:120],
                email=safe(data['email'])[:254],
                organisation=safe(data['organisation'])[:160],
                location=safe(data['location'])[:160],
                portfolio_url=safe(data['portfolio_url'])[:500],
                consent_given=data['consent'],
                inquiry_type='career',
                message=safe(data['message'])[:10000],
                referral_source=safe(data['referral_source'])[:160],
            )
            cache.set(rate_key, recent_submissions + 1, timeout=10 * 60)

            try:
                EmailMessage(
                    subject='New careers interest: ' + inquiry.full_name,
                    body=(
                        f"Name: {inquiry.full_name}\n"
                        f"Email: {inquiry.email}\n"
                        f"Area of interest: {inquiry.organisation or 'Not provided'}\n"
                        f"Based in: {inquiry.location or 'Not provided'}\n"
                        f"Heard about us: {inquiry.referral_source or 'Not provided'}\n"
                        f"Portfolio or CV: {inquiry.portfolio_url or 'Not provided'}\n\n"
                        f"About:\n{inquiry.message}"
                    ),
                    from_email=settings.DEFAULT_FROM_EMAIL,
                    to=[settings.CONTACT_EMAIL],
                    reply_to=[inquiry.email],
                ).send()

                EmailMessage(
                    subject='We have received your details | Korva Labs',
                    body=(
                        f"Hi {inquiry.full_name},\n\n"
                        "Thank you for your interest in Korva Labs. We have received your details and will keep them on file.\n\n"
                        "We are not hiring right now, but when a suitable role opens, we will be in touch. If you would like your details removed, just reply to this email.\n\n"
                        "Warm regards,\n"
                        "The Korva Labs Team"
                    ),
                    from_email=settings.DEFAULT_FROM_EMAIL,
                    to=[inquiry.email],
                ).send()
            except Exception:
                logger.exception('Could not send a Korva Labs career-interest email.')

            request.session['careers_submitted'] = True
            return redirect('careers_thank_you')

        messages.error(request, 'Please check the form and provide valid details.')

    return render(request, 'careers.html', {'career_form': form})


def careers_thank_you(request):
    if not request.session.pop('careers_submitted', False):
        return redirect('careers')
    return render(request, 'careers_thank_you.html')


def page_not_found(request, exception):
    return render(request, '404.html', status=404)