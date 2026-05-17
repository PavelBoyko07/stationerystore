from django.contrib import admin
from .models import Product, Category, Supplier, Client, Order, OrderItem

# ---------------------
# Category
# ---------------------
@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("name", "parent_category")
    search_fields = ("name",)
    list_filter = ("parent_category",)


# ---------------------
# Supplier
# ---------------------
@admin.register(Supplier)
class SupplierAdmin(admin.ModelAdmin):
    list_display = ("company_name", "contact_person", "phone", "email")
    search_fields = ("company_name", "contact_person", "phone", "email")


# ---------------------
# Product
# ---------------------
@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ("name", "sku", "category", "supplier", "unit_price", "current_stock", "is_low_stock")
    list_filter = ("category", "supplier")
    search_fields = ("name", "sku")
    autocomplete_fields = ("category", "supplier")


# ---------------------
# Client
# ---------------------
@admin.register(Client)
class ClientAdmin(admin.ModelAdmin):
    list_display = ("name", "type", "phone", "discount")
    list_filter = ("type",)
    search_fields = ("name", "phone")


# ---------------------
# OrderItem (inline for Order)
# ---------------------
class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 1
    autocomplete_fields = ("product",)


# ---------------------
# Order
# ---------------------
@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ("id", "client", "order_date", "total_amount", "status")
    list_filter = ("status", "order_date")
    search_fields = ("client__name",)
    inlines = [OrderItemInline]
    autocomplete_fields = ("client",)