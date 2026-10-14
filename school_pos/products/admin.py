from django.contrib import admin
from django.utils.html import format_html

from .models import Product


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "price", "stock", "colored_category")
    list_filter = ("category",)
    search_fields = ("name",)
    list_editable = ("price", "stock")
    fields = ("name", "category", "price", "stock")
    list_per_page = 50

    def colored_category(self, obj):
        """Render the category as a coloured tag in the changelist."""
        colors = {
            "academic": "blue",
            "products": "green",
        }
        return format_html(
            '<span style="color: {}; font-weight: bold;">{}</span>',
            colors.get(obj.category, "black"),
            obj.get_category_display(),
        )

    colored_category.short_description = "Category"
    colored_category.admin_order_field = "category"