from django.db import models
from django.contrib.auth.models import AbstractBaseUser, BaseUserManager

# Category and Recipe models
class Category(models.Model):
    name = models.CharField(max_length=100)
    image = models.ImageField(upload_to='category_images/', blank=True, null=True)

    def __str__(self):
        return self.name

class Recipe(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True, null=True)
    image = models.ImageField(upload_to='recipe_images/', blank=True, null=True)
    ingredients = models.TextField(blank=True, null=True)
    instructions = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.name

# AdminUser custom models
class AdminUserManager(BaseUserManager):
    def create_admin(self, username, password=None):
        admin = self.model(username=username)
        admin.set_password(password)
        admin.save(using=self._db)
        return admin

class AdminUser(AbstractBaseUser):
    username = models.CharField(max_length=150, unique=True)
    email = models.EmailField(blank=True, null=True)
    date_joined = models.DateTimeField(auto_now_add=True)

    objects = AdminUserManager()

    USERNAME_FIELD = 'username'

    def __str__(self):
        return self.username
