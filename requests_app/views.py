from django.contrib import messages
from django.shortcuts import render, redirect
from .models import Lead

def home(request):
    if request.method == "POST":
        name = request.POST.get("name")
        phone = request.POST.get("phone")
        message = request.POST.get("message")

        Lead.objects.create(
            name=name,
            phone=phone,
            message=message
        )

        messages.success(request, "Заявка успешно отправлена!")
        return redirect("home")

    return render(request, "home.html")
