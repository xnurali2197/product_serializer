class Product(models.Model):
    name = models.CharField(max_length=100)
    price = models.FloatField()
