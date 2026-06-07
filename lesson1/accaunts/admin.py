from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser


admin.site.register(CustomUser, UserAdmin)
list_display = ('username',  'first_name', 'last_name', 'password')
search_fields = ('username', 'first_name', 'last_name')
list_filter = ('username', 'first_name', 'last_name')





# Register your models here.
