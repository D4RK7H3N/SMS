from django.db import models


class Product(models.Model):
    """A sellable item at the cashier counter.

    Was previously conflated with tuition line items, so `tuition_type` held
    billing periods (Quarter / Semester / Other) and was required. It is now
    `category`, with the same two buckets the cashier UI groups by.
    """

    CATEGORY_CHOICES = [
        ("academic", "Academic"),
        ("products", "Product & Supplies"),
    ]

    name = models.CharField(max_length=200)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.IntegerField(null=True, blank=True)  # null = no stock tracking
    category = models.CharField(
        max_length=20,
        choices=CATEGORY_CHOICES,
        default="products",
        help_text="Groups the item on the cashier checkout tabs.",
    )

    def __str__(self):
        return self.name

    @property
    def is_academic(self):
        return self.category == "academic"