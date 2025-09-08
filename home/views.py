from django.shortcuts import render
import requests
from django.contrib import messages

# Telegram setup
BOT_TOKEN = "8122229866:AAFLjCShAAggOsF1Y6tZ9nYop9L3PBHSABI"
CHAT_ID = "6255035957"
TELEGRAM_URL = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"

def homePage(request):
    return render(request, 'home.html')

def studentsPage(request):
    return render(request, 'students.html')

def coursePage(request):
    return render(request, 'course.html')

def contactsPage(request):
    if request.method == 'POST':
        full_name = request.POST.get('full_name')
        email = request.POST.get('email')
        message_text = request.POST.get('message')

        telegram_message = (
            f"New Contact Form Submission\n\n"
            f"Name: {full_name}\n"
            f"Email: {email}\n"
            f"Message: {message_text}"
        )

        try:
            response = requests.post(TELEGRAM_URL, data={
                "chat_id": CHAT_ID,
                "text": telegram_message
            })
            if response.status_code == 200:
                messages.success(request, "✅ Your message has been sent successfully!")
            else:
                messages.error(request, f"⚠️ Failed to notify admin. Telegram response: {response.text}")
        except Exception as e:
            messages.error(request, f"⚠️ Something went wrong: {e}")

    return render(request, 'contacts.html')
