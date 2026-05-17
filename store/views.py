from django.shortcuts import get_object_or_404
from django.db.models import F, Q
from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm
from django.contrib import messages
from django.contrib.auth.decorators import login_required

from .models import Product, Category, Supplier, Client, Order


@login_required  # <- эта строчка защищает страницу
def index(request):
    context = {
        "products_count": Product.objects.count(),
        "categories_count": Category.objects.count(),
        "suppliers_count": Supplier.objects.count(),
        "clients_count": Client.objects.count(),
        "orders_count": Order.objects.count(),
        "low_stock_products": Product.objects.filter(
            current_stock__lte=F("min_stock_level")
        ).order_by('current_stock')[:5],  # 5 товаров с наименьшим остатком
        "orders": Order.objects.select_related("client").order_by('-order_date')[:5],  # последние 5 заказов
        "products": Product.objects.all().order_by('-id')[:6],  # последние 6 товаров
    }
    return render(request, "index.html", context)


def product_list(request):
    query = request.GET.get("q", "")
    products = Product.objects.select_related("category", "supplier")

    if query:
        products = products.filter(
            Q(name__icontains=query) |
            Q(sku__icontains=query)
        )

    return render(request, "products/product_list.html", {
        "products": products,
        "query": query,
    })


def product_detail(request, pk):
    product = get_object_or_404(Product, pk=pk)
    return render(request, "products/product_detail.html", {
        "product": product
    })


def category_list(request):
    categories = Category.objects.all()
    return render(request, "categories/category_list.html", {
        "categories": categories
    })


def category_detail(request, pk):
    category = get_object_or_404(Category, pk=pk)
    products = Product.objects.filter(category=category)

    return render(request, "categories/category_detail.html", {
        "category": category,
        "products": products,
    })


def supplier_list(request):
    suppliers = Supplier.objects.all()
    return render(request, "suppliers/supplier_list.html", {
        "suppliers": suppliers
    })


def supplier_detail(request, pk):
    supplier = get_object_or_404(Supplier, pk=pk)
    products = Product.objects.filter(supplier=supplier)

    return render(request, "suppliers/supplier_detail.html", {
        "supplier": supplier,
        "products": products,
    })


def client_list(request):
    clients = Client.objects.all()
    return render(request, "clients/client_list.html", {
        "clients": clients
    })


def client_detail(request, pk):
    client = get_object_or_404(Client, pk=pk)
    orders = Order.objects.filter(client=client)

    return render(request, "clients/client_detail.html", {
        "client": client,
        "orders": orders,
    })


def order_list(request):
    orders = Order.objects.select_related("client").all()
    return render(request, "orders/order_list.html", {
        "orders": orders
    })


def order_detail(request, pk):
    order = get_object_or_404(Order, pk=pk)
    return render(request, "orders/order_detail.html", {
        "order": order
    })

def register(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Аккаунт создан! Теперь можете войти.")
            return redirect('store:login')
    else:
        form = UserCreationForm()
    return render(request, 'auth/register.html', {'form': form})

@login_required
def index(request):
    # пример для главной
    return render(request, 'index.html')