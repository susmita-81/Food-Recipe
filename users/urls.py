from django.urls import path
from . import views

urlpatterns = [
    path('home/', views.user_dashboard, name='user_dashboard'),  # <- this name must match
    path('', views.home, name='home'),
    path('register/', views.register, name='register'),
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),
    path('categories/', views.category_list, name='category_list'),
    path('category/<int:category_id>/', views.recipes_by_category, name='recipes_by_category'),
    path('recipe/<int:recipe_id>/', views.recipe_detail, name='recipe_detail'),
    path('search/', views.search_recipes, name='search_recipes'),
    path('admin-login/', views.admin_login, name='admin_login'),  # new admin login


]
