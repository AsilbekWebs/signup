from django.shortcuts import render, redirect
from django.views import View
from .models import CustomUser
from .forms import UserForm


class SignUp(View):
    def get(self, request):
        form = UserForm()
        return render(request, 'accaunts/signup.html', {'form': form})

    def post(self, request):
        form = UserForm(request.POST)
        if form.is_valid():
            CustomUser.objects.create_user(**form.cleaned_data)
            return redirect('home')

        return render(request, 'accaunts/signup.html', {'form': form})


def home(request):
    return render(request,'accaunts/home.html')
