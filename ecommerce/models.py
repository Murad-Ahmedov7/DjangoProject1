from django.db import models
from django.utils.text import slugify

# Create your models here.


class Product(models.Model):
    name = models.CharField(max_length=100)
    slug = models.SlugField(max_length=220, unique=True, blank=True)
    price = models.FloatField()
    quantity = models.IntegerField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    imageUrl= models.URLField(blank=True)

    def __str__(self):
        return self.name

    class Meta:
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['slug']),
            models.Index(fields=['-created_at']),
        ]

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        if not self.slug:
            base=slugify(self.name)[:200]
            slug=base
            i=1
            while Product.objects.filter(slug=slug).exists():
                i+=1
                slug=f"{base}-{i}"
            self.slug=slug

        super().save(*args, **kwargs)
    # Product(id)
    # Slug+
    # Name+
    # Price+
    # Quantity
    # ImageUrl
