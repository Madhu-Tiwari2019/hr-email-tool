from django.shortcuts import render
from django.core.mail import send_mail
from django.conf import settings

# Create your views here.


# Email Templates
SELECTION_TEMPLATE = """Dear {name},

We are pleased to inform you that you have been selected for the position of {position}.

Please reply to this email to confirm your acceptance.

Best regards,
HR Team
"""

REJECTION_TEMPLATE = """Dear {name},

Thank you for applying for the position of {position}.

We regret to inform you that we have decided to move forward with other candidates.

Best regards,
HR Team
"""

def hr_email_view(request):
    message = ""
    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        position = request.POST.get("position")
        status = request.POST.get("status")

        if status == "selected":
            body = SELECTION_TEMPLATE.format(name=name, position=position)
            subject = f"Congratulations! Selection for {position}"
        else:
            body = REJECTION_TEMPLATE.format(name=name, position=position)
            subject = f"Update on your application for {position}"

        try:
            send_mail(
                subject,
                body,
                settings.EMAIL_HOST_USER,
                [email],
                fail_silently=False,
            )
            message = f"Email successfully sent to {name}!"
        except Exception as e:
            message = f"Failed to send email: {e}"

    return render(request, "index.html", {"message": message})
