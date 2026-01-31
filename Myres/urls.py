from django.urls import path
from . import views

urlpatterns = [
    path("menu/", views.menu_list, name="menu_list"),
    path("menu/<int:item_id>/", views.menu_detail, name="menu_detail"),
    path("category/<int:category_id>/", views.menu_by_category, name="menu_by_category"),
]
