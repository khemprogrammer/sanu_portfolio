from django.shortcuts import render
from django.http import HttpResponseRedirect
from django.urls import reverse
from django.core.mail import send_mail
from django.conf import settings

# Create your views here.

def home(request):
    """Home page view - renders the portfolio homepage"""
    return render(request, 'portfolio/index.html')

def contact(request):
    """Contact form submission handler"""
    if request.method == 'POST':
        name = request.POST.get('name', '')
        email = request.POST.get('email', '')
        subject = request.POST.get('subject', '')
        message = request.POST.get('message', '')
        
        # Validate form data
        if name and email and message:
            try:
                # Send email (configure your email settings in settings.py)
                if hasattr(settings, 'EMAIL_HOST') and settings.EMAIL_HOST:
                    send_mail(
                        subject=f"Portfolio Contact: {subject or 'No Subject'}",
                        message=f"Name: {name}\nEmail: {email}\n\nMessage:\n{message}",
                        from_email=settings.DEFAULT_FROM_EMAIL,
                        recipient_list=[settings.CONTACT_EMAIL] if hasattr(settings, 'CONTACT_EMAIL') else [settings.EMAIL_HOST_USER],
                        fail_silently=False,
                    )
                    
                # For demonstration, we'll just redirect with success message
                # In production, you'd want to handle this more gracefully
                return render(request, 'portfolio/index.html', {
                    'success_message': f'Thank you, {name}! Your message has been sent successfully.'
                })
            except Exception as e:
                return render(request, 'portfolio/index.html', {
                    'error_message': 'Sorry, there was an error sending your message. Please try again.'
                })
        else:
            return render(request, 'portfolio/index.html', {
                'error_message': 'Please fill in all required fields.'
            })
    
    return render(request, 'portfolio/index.html')
