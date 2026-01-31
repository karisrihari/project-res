from django.shortcuts import render, get_object_or_404
from .models import MenuItem, Category

def menu_list(request):
    items = MenuItem.objects.all()
    return render(request, "menu.html", {"menu": items})

def menu_detail(request, item_id):
    item = get_object_or_404(MenuItem, id=item_id)
    return render(request, "menu.html", {"item": item})

def menu_by_category(request, category_id):
    category = get_object_or_404(Category, id=category_id)
    items = MenuItem.objects.filter(category=category)
    return render(request, "menu.html", {"category": category, "items": items})
