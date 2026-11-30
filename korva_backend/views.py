import logging

from django.conf import settings
from django.contrib import messages
from django.core.mail import EmailMessage
from django.shortcuts import redirect, render
from django.views.decorators.http import require_http_methods

from library.forms import ContactForm

logger = logging.getLogger(__name__)


@require_http_methods(['GET', 'POST'])
def home(request):
    form = ContactForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        data = form.cleaned_data
        try:
            EmailMessage(
                subject=f"Korva Labs website enquiry from {data['name']}",
                body=(
                    f"Name: {data['name']}\n"
                    f"Email: {data['email']}\n"
                    f"Reaching out as: {data['role']}\n\n"
                    f"{data['message']}"
                ),
                from_email=settings.DEFAULT_FROM_EMAIL,
                to=[settings.CONTACT_EMAIL],
                reply_to=[data['email']],
            ).send()
        except Exception:
            logger.exception('Could not send the Korva Labs contact form email.')
            messages.error(request, 'Your message could not be sent right now. Please try again later.')
        else:
            messages.success(request, 'Thank you for your message. We will be in touch soon.')
            response = redirect('home')
            response['Location'] += '#contact'
            return response
    elif request.method == 'POST':
        messages.error(request, 'Please check the form and provide valid contact details.')

    return render(request, 'index.html', {'contact_form': form})


def page_not_found(request, exception):
    return render(request, '404.html', status=404)