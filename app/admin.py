# app/admin.py
from django.contrib import admin
from .models import Stats  # Yashirin belgilardan qutulish uchun buni o'chirib qayta yozing

admin.site.register(Stats)