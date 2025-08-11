from django.contrib import admin
from .models import Product


class productsAdmin(admin.ModelAdmin):
    search_fields = ("title",)
    prepopulated_fields = {'slug': ("title", )}

admin.site.register(Product, productsAdmin)