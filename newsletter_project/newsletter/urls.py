from django.urls import path
from . import views

urlpatterns = [
    path('model/', views.signup_model, name='signup_model'),
    path('manual/', views.signup_manual, name='signup_manual'),
    path('success/', views.newsletter_success, name='newsletter_success'),
]
