from django.contrib import admin
from .models import Category, Recipe

# Inline recipes inside Category
class RecipeInline(admin.TabularInline):
    model = Recipe
    extra = 1

# Category admin
class CategoryAdmin(admin.ModelAdmin):
    inlines = [RecipeInline]
    list_display = ('name', 'image')

# Recipe admin
@admin.register(Recipe)
class RecipeAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'description', 'ingredients', 'instructions')

# Register Category only (Recipe is already registered with @admin.register)
admin.site.register(Category, CategoryAdmin)
