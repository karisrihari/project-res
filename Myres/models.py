from django.db import models
# Category model (Example: Starters, Main Course, Beverages)
class Category(models.Model):
    name = models.CharField(max_length=100)
    def __str__(self):
        return self.name
# MenuItem model (Food)
class MenuItem(models.Model):
    name = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    price = models.DecimalField(max_digits=9, decimal_places=2) 
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    def __str__(self):
        return self.name
