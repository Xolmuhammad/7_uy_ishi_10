from django.shortcuts import render,redirect,get_object_or_404
from .models import Category, Product,Order,OrderProduct
from django.contrib.auth.decorators import login_required
import stripe
from django.conf import settings

def index(request):
    categories = Category.objects.all()
    category_id = request.GET.get('category')
    if category_id:
        products = Product.objects.filter(category_id=category_id)
    else:
        products = Product.objects.all()

    return render(request, 'index.html', {'categories': categories, 'products': products})


def product_detail(request, pk):
    product = get_object_or_404(Product, pk=pk)
    return render(request, 'detail.html', {'product': product})



@login_required
def add_to_cart(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    order, created = Order.objects.get_or_create(customer=request.user, complete=False)
    order_item, created = OrderProduct.objects.get_or_create(order=order, product=product)
    order_item.quantity += 1
    order_item.save()
    return redirect('index')


# shop/views.py



stripe.api_key = settings.STRIPE_SECRET_KEY


def checkout(request):
    order, created = Order.objects.get_or_create(customer=request.user, complete=False)
    items = order.orderproduct_set.all()
    context = {'items': items, 'order': order}
    return render(request, 'checkout.html', context)


def create_checkout_session(request):
    order = Order.objects.get(customer=request.user, complete=False)

    checkout_session = stripe.checkout.Session.create(
        payment_method_types=['card'],
        line_items=[
            {
                'price_data': {
                    'currency': 'usd',
                    'product_data': {
                        'name': 'Order #' + str(order.id),
                    },
                    'unit_amount': int(order.get_cart_total * 100),
                },
                'quantity': 1,
            },
        ],
        mode='payment',
        success_url=request.build_absolute_uri('/success/'),
        cancel_url=request.build_absolute_uri('/cancel/'),
    )
    return redirect(checkout_session.url, code=303)


def success_view(request):
    order = Order.objects.get(customer=request.user, complete=False)
    order.complete = True
    order.save()
    return render(request, 'success.html')


def cancel_view(request):
    return render(request, 'cancel.html')