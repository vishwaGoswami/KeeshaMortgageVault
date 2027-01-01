from django.shortcuts import render

def Home(request):
    return render(request, 'core/home.html')

def contact(request):
    return render(request, 'core/contact.html')

def emi_calculator(request):
    return render(request, 'core/emi_calculator.html')


def affordability_calculator(request):
    return render(request, 'core/affordability_calculator.html')


def mortgage_options(request):
    return render(request, 'core/mortgage_options.html')

def home_purchase(request):
    return render(request, 'core/home_purchase.html')

def home_refinance(request):
    return render(request, 'core/home_refinance.html')

def first_time_buyer(request):
    return render(request, 'core/first_time_buyer.html')
    
def investment_property(request):
    return render(request, 'core/investment_property.html')

def consultation(request):
    return render(request, 'core/consultation.html')

def about(request):
    return render(request, 'core/about.html')
