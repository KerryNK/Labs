import logging

from django.conf import settings
from django.contrib import messages
from django.core.mail import EmailMessage
from django.shortcuts import redirect, render
from django.views.decorators.http import require_http_methods

from library.forms import ContactForm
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
    form = ContactForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        data = form.cleaned_data
        inquiry = Inquiry.objects.create(
            full_name=data['name'],
            email=data['email'],
            organisation=data['organisation'],
            inquiry_type='career',
            message=data['message'],
            referral_source=data['referral_source'],
        )

        try:
            EmailMessage(
                subject='Korva Labs career interest',
                body=(
                    f"Name: {inquiry.full_name}\n"
                    f"Email: {inquiry.email}\n"
                    f"Area of interest: {inquiry.organisation or 'Not provided'}\n"
                    f"How did you hear about us: {inquiry.referral_source or 'Not provided'}\n\n"
                    f"{inquiry.message}"
                ),
                from_email=settings.DEFAULT_FROM_EMAIL,
                to=[settings.CONTACT_EMAIL],
                reply_to=[inquiry.email],
            ).send()

            EmailMessage(
                subject='We received your career interest',
                body=(
                    f"Hi {inquiry.full_name},\n\n"
                    "Thank you for sharing your interest in Korva Labs. We are not currently hiring, but we have saved your details and will consider you first if a suitable role becomes available.\n\n"
                    "Korva Labs"
                ),
                from_email=settings.DEFAULT_FROM_EMAIL,
                to=[inquiry.email],
            ).send()
        except Exception:
            logger.exception('Could not send a Korva Labs career-interest email.')
            messages.warning(request, 'Your career interest was saved. Email confirmation may be delayed.')
        else:
            messages.success(request, 'Thank you. Your career interest has been submitted.')

        return redirect('careers')

    if request.method == 'POST':
        messages.error(request, 'Please check the form and provide valid details.')

    return render(request, 'careers.html', {'career_form': form})


def page_not_found(request, exception):
    return render(request, '404.html', status=404)