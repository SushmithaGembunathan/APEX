from django.shortcuts import render
from .forms import DSAForm
from .models import DSAProgress

def add_dsa(request):

    if request.method == "POST":
        form = DSAForm(request.POST)

        if form.is_valid():
            form.save()

    else:
        form = DSAForm()

    return render(
        request,
        "dashboard/add_dsa.html",
        {"form":form}
    )
def home(request):
    return render(request, 'dashboard/home.html')