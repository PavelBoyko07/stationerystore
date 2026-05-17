from decimal import Decimal

from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator


class Category(models.Model):
    name = models.CharField(max_length=100, unique=True)
    parent_category = models.ForeignKey(
        "self",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="subcategories"
    )

    def __str__(self):
        return self.name


class Supplier(models.Model):
    company_name = models.CharField(max_length=255)
    contact_person = models.CharField(max_length=150, null=True, blank=True)
    phone = models.CharField(max_length=20)
    email = models.EmailField(max_length=100, null=True, blank=True)

    def __str__(self):
        return self.company_name


class Product(models.Model):
    sku = models.CharField(max_length=50, unique=True)
    name = models.CharField(max_length=255)

    category = models.ForeignKey(
        Category,
        on_delete=models.PROTECT,
        related_name="products"
    )

    supplier = models.ForeignKey(
        Supplier,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="products"
    )

    unit_price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        validators=[MinValueValidator(0)]
    )

    wholesale_price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        validators=[MinValueValidator(0)]
    )

    current_stock = models.IntegerField(default=0)
    min_stock_level = models.IntegerField(default=5)
    description = models.TextField(null=True, blank=True)

    def __str__(self):
        return self.name

    def is_low_stock(self):
        return self.current_stock <= self.min_stock_level


class Client(models.Model):
    CLIENT_TYPES = [
        ("Юр. лицо", "Юр. лицо"),
        ("Физ. лицо", "Физ. лицо"),
        ("ИП", "ИП"),
    ]

    name = models.CharField(max_length=255)
    type = models.CharField(max_length=50, choices=CLIENT_TYPES)
    phone = models.CharField(max_length=20, null=True, blank=True)

    discount = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        default=0.00,
        validators=[MinValueValidator(0), MaxValueValidator(100)]
    )

    def __str__(self):
        return self.name


class Order(models.Model):
    STATUS_CHOICES = [
        ("Оформлен", "Оформлен"),
        ("Оплачен", "Оплачен"),
        ("Отгружен", "Отгружен"),
        ("Отменен", "Отменен"),
    ]

    client = models.ForeignKey(
        Client,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="orders"
    )

    order_date = models.DateTimeField(auto_now_add=True)

    total_amount = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0,
        validators=[MinValueValidator(0)]
    )

    status = models.CharField(
        max_length=50,
        choices=STATUS_CHOICES,
        default="Оформлен"
    )

    def __str__(self):
        return f"Заказ №{self.id}"


class OrderItem(models.Model):
    order = models.ForeignKey(
        Order,
        on_delete=models.CASCADE,
        related_name="items"
    )

    product = models.ForeignKey(
        Product,
        on_delete=models.PROTECT,
        related_name="order_items"
    )

    quantity = models.IntegerField(validators=[MinValueValidator(1)])

    unit_price_at_order: Decimal = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    def __str__(self):
        return f"{self.product.name} x {self.quantity}"

    def get_total_price(self):
        return self.quantity * self.unit_price_at_order