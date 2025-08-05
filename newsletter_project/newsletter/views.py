from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import SubscriberModelForm, SubscriberManualForm
from .models import Subscriber

def signup_model(request):
    if request.method == 'POST':
        form = SubscriberModelForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Successfully subscribed!")
            return redirect('newsletter_success')
        else:
            messages.error(request, "Please fix the errors below.")
    else:
        form = SubscriberModelForm()
    return render(request, 'newsletter/signup_model.html', {'form': form})

def signup_manual(request):
    if request.method == 'POST':
        form = SubscriberManualForm(request.POST)
        if form.is_valid():
            Subscriber.objects.create(**form.cleaned_data)
            messages.success(request, "Successfully subscribed!")
            return redirect('newsletter_success')
        else:
            messages.error(request, "Please fix the errors below.")
    else:
        form = SubscriberManualForm()
    return render(request, 'newsletter/signup_manual.html', {'form': form})

def newsletter_success(request):
    return render(request, 'newsletter/success.html')
