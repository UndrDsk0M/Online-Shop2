from django.db import models
from django.utils.translation import gettext_lazy as _

# Create your models here.
class Product(models.Model):
    title = models.CharField(_("title"), max_length=50) 
    image = models.ImageField(_("image"), upload_to='products')
    category = models.CharField(_("category"), max_length=25)
    slug = models.SlugField(_("flag"), unique=True)
    
    isStar = models.BooleanField(_(""))
    
    def __str__(self):
        return self.title
    