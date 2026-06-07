from django.urls import path
from accaunts.views import home, SignUp

urlpatterns = [
    path('signup', SignUp.as_view(),name='signup'),
]