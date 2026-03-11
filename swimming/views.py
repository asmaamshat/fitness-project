from django.shortcuts import render

def swimming_page(request):
    return render(request, 'swimming/swimming.html')