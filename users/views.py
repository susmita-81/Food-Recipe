from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from .models import Category, Recipe
from django.shortcuts import render
from .models import Recipe
from django.urls import reverse
from django.contrib.auth import logout
from django.shortcuts import redirect
from django.views.decorators.csrf import csrf_exempt
from .models import AdminUser

from django.shortcuts import render
from .models import Recipe





from .models import Recipe, Category
from django.db.models import Q

from django.contrib.admin.views.decorators import staff_member_required
from django.shortcuts import redirect

def user_dashboard(request):
    return render(request, 'users/home.html')  # or any template you want
@staff_member_required(login_url='/login/')
def admin_dashboard(request):
    # Your admin dashboard view
    return render(request, 'admin/dashboard.html')


def search_recipes(request):
    query = request.GET.get('q', '')  # Get search query
    filtered_recipes = []

    if query:
        # Search across all recipes: name, description, ingredients
        filtered_recipes = Recipe.objects.filter(
            Q(name__icontains=query) |
            Q(description__icontains=query) |
            Q(ingredients__icontains=query)
        )

    return render(request, 'users/search_results.html', {
        'recipes': filtered_recipes,
        'query': query
    })

# Home page
def home(request):
    recipes = Recipe.objects.all()  # fetch all recipes
    return render(request, 'users/home.html', {'recipes': recipes})



# Page to select category
def category_list(request):
    categories = Category.objects.all()
    return render(request, 'users/category_list.html', {'categories': categories})

# Page to show recipes of selected category
def recipes_by_category(request, category_id):
    category = get_object_or_404(Category, id=category_id)
    recipes = Recipe.objects.filter(category=category)
    return render(request, 'users/recipes_by_category.html', {'category': category, 'recipes': recipes})

# Recipe details page
def recipe_detail(request, recipe_id):
    recipe = get_object_or_404(Recipe, id=recipe_id)
    return render(request, 'users/recipe_detail.html', {'recipe': recipe})

# Register view
def register(request):
    if request.method == 'POST':
        username = request.POST['username']
        email = request.POST['email']
        password = request.POST['password']
        password2 = request.POST['password2']

        if password != password2:
            messages.error(request, "Passwords do not match")
            return redirect('register')

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists")
            return redirect('register')

        if User.objects.filter(email=email).exists():
            messages.error(request, "Email already exists")
            return redirect('register')

        user = User.objects.create_user(username=username, email=email, password=password)
        user.save()
        messages.success(request, "Registration successful. Please login.")
        return redirect('login')

    return render(request, 'users/register.html')

# Login view

# User login view
def user_login(request):
    if request.method == 'POST':
        username = request.POST.get('username', '')
        password = request.POST.get('password', '')

        user = authenticate(request, username=username, password=password)

        if user is not None:
            if not user.is_staff and not user.is_superuser:  # only regular users
                login(request, user)
                return redirect('user_dashboard')  # your user panel
            else:
                messages.error(request, "Admins cannot log in here.")
        else:
            messages.error(request, "Invalid username or password")

        return redirect('login')

    return render(request, 'users/login.html')


def admin_login(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        try:
            admin = AdminUser.objects.get(username=username)
            if admin.check_password(password):
                request.session['admin_id'] = admin.id  # store admin session
                return redirect('admin_dashboard')
            else:
                messages.error(request, "Incorrect password")
        except AdminUser.DoesNotExist:
            messages.error(request, "Admin not found")
        
        return redirect('admin_login')

    return render(request, 'users/admin_login.html')


def admin_required(view_func):
    def wrapper(request, *args, **kwargs):
        if 'admin_id' in request.session:
            return view_func(request, *args, **kwargs)
        return redirect('admin_login')
    return wrapper
# Logout view

def user_logout(request):
    logout(request)
    return redirect('login') 

def admin_logout(request):
    logout(request)
    return redirect('admin_login')
