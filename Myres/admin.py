from django.contrib import admin

# Register your models here.
from .models import Category, MenuItem
                                              # Register models so they appear in the admin panel
admin.site.register(Category)
admin.site.register(MenuItem)