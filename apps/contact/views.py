from django.shortcuts import render

from .forms import ContactForm


def index(request):
    """
    Handle contact form display and submission.
    """
    form = ContactForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        # TODO: send email or store submission
        form = ContactForm()
    return render(request, 'contact/index.html', {'form': form})
