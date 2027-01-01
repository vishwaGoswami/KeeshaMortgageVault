from django.urls import path
from . import views

urlpatterns = [
    path('',views.Home,name='home'),
    path('contact/', views.contact, name='contact'),
    path('emi-calculator/', views.emi_calculator, name='emi_calculator'),
    path('affordability-calculator/', views.affordability_calculator, name='affordability_calculator'),
    path('mortgage-options/', views.mortgage_options, name='mortgage_options'),
    path('home-purchase/', views.home_purchase, name='home_purchase'),
    path('home-refinance/', views.home_refinance, name='home_refinance'),
    path('first-time-buyer/', views.first_time_buyer, name='first_time_buyer'),
    path('investment-property/', views.investment_property, name='investment_property'),
    path('consultation/', views.consultation, name='consultation'),
    path('about/', views.about, name='about'),
]