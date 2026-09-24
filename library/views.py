import json
from pathlib import Path

from django.core.exceptions import ValidationError
from django.core.validators import validate_email
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods

from .models import Document

MAX_FILE_SIZE = 10 * 1024 * 1024
ALLOWED_EXTENSIONS = {'pdf', 'doc', 'docx', 'md'}


def serialize_document(document):
    return {
        'id': document.id,
        'title': document.title,
        'category': document.category,
        'description': document.description,
        'file': document.file.url,
        'created_at': document.created_at.isoformat(),
    }


@csrf_exempt
@require_http_methods(['GET', 'POST'])
def documents(request):
    if request.method == 'GET':
        return JsonResponse({'documents': [serialize_document(document) for document in Document.objects.all()]})

    uploaded_file = request.FILES.get('file')
    title = request.POST.get('title', '').strip()
    category = request.POST.get('category', '').strip()
    description = request.POST.get('description', '').strip()

    if not title or not category or not description or uploaded_file is None:
        return JsonResponse({'error': 'Title, type, description, and file are required.'}, status=400)
    if category not in dict(Document.CATEGORY_CHOICES):
        return JsonResponse({'error': 'Choose a valid publication type.'}, status=400)
    if uploaded_file.size > MAX_FILE_SIZE:
        return JsonResponse({'error': 'Files must be 10 MB or smaller.'}, status=400)
    if Path(uploaded_file.name).suffix.lower().lstrip('.') not in ALLOWED_EXTENSIONS:
        return JsonResponse({'error': 'Only PDF, DOC, DOCX, and Markdown files are accepted.'}, status=400)

    document = Document(title=title, category=category, description=description, file=uploaded_file)
    try:
        document.full_clean()
        document.save()
    except ValidationError as error:
        return JsonResponse({'error': error.messages[0]}, status=400)

    return JsonResponse({'document': serialize_document(document)}, status=201)
