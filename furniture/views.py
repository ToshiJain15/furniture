from django.shortcuts import render, redirect, get_object_or_404
from .models import Category, Product, Order, OrderItem
from django.conf import settings
from django.http import Http404
import razorpay

# Razorpay Client
client = razorpay.Client(auth=("rzp_test_mock_key", "rzp_test_mock_secret"))

def home(request):
    categories = Category.objects.all()
    featured_products = Product.objects.filter(is_featured=True)[:3]
    return render(request, 'home.html', {
        'categories': categories,
        'featured_products': featured_products
    })

def collection_view(request, slug=None):
    categories = Category.objects.all()
    
    # If no slug, show all products
    if slug is None:
        products = Product.objects.all()
        return render(request, 'products.html', {
            'category': None,
            'categories': categories,
            'products': products
        })
    
    # Check if slug is a category
    category = Category.objects.filter(slug=slug).first()
    if category:
        products = Product.objects.filter(category=category)
        return render(request, 'products.html', {
            'category': category,
            'categories': categories,
            'products': products
        })
    
    # Check if slug is a product
    product = Product.objects.filter(slug=slug).first()
    if product:
        related_products = Product.objects.filter(category=product.category).exclude(id=product.id)[:3]
        features_list = [f.strip() for f in product.features.split(',')] if product.features else []
        return render(request, 'product_detail.html', {
            'product': product,
            'related_products': related_products,
            'features_list': features_list
        })
    
    # Neither found
    raise Http404("The requested item was not found in our collection.")

def about(request):
    featured_products = Product.objects.filter(is_featured=True)[:2]
    return render(request, 'about.html', {'featured_products': featured_products})

def contact(request):
    return render(request, 'contact.html')

# --- Shopping Cart Logic ---
def get_cart(request):
    return request.session.get('cart', {})

def add_to_cart(request, product_id):
    cart = request.session.get('cart', {})
    product_id_str = str(product_id)
    if product_id_str in cart:
        cart[product_id_str] += 1
    else:
        cart[product_id_str] = 1
    request.session['cart'] = cart
    return redirect('furniture:cart_detail')

def remove_from_cart(request, product_id):
    cart = request.session.get('cart', {})
    product_id_str = str(product_id)
    if product_id_str in cart:
        del cart[product_id_str]
    request.session['cart'] = cart
    return redirect('furniture:cart_detail')

def cart_detail(request):
    cart = get_cart(request)
    cart_items = []
    total_price = 0
    for product_id, quantity in cart.items():
        try:
            product = Product.objects.get(id=product_id)
            item_total = product.price * quantity
            total_price += item_total
            cart_items.append({
                'product': product,
                'quantity': quantity,
                'item_total': item_total
            })
        except Product.DoesNotExist:
            continue
    return render(request, 'cart.html', {
        'cart_items': cart_items,
        'total_price': total_price
    })

def checkout(request):
    cart = get_cart(request)
    if not cart:
        return redirect('furniture:product_list')
    
    total_price = 0
    cart_items = []
    for product_id, quantity in cart.items():
        product = get_object_or_404(Product, id=product_id)
        item_total = (product.price or 0) * quantity
        total_price += item_total
        cart_items.append({
            'product': product,
            'quantity': quantity,
            'item_total': item_total
        })

    if request.method == 'POST':
        order = Order.objects.create(
            first_name=request.POST.get('first_name'),
            last_name=request.POST.get('last_name'),
            email=request.POST.get('email'),
            address=request.POST.get('address'),
            city=request.POST.get('city'),
            postal_code=request.POST.get('postal_code'),
            total_paid=total_price
        )
        for product_id, quantity in cart.items():
            product = get_object_or_404(Product, id=product_id)
            OrderItem.objects.create(
                order=order,
                product=product,
                price=product.price or 0,
                quantity=quantity
            )
        
        DATA = {
            "amount": int(total_price * 100),
            "currency": "INR",
            "receipt": f"receipt_{order.id}",
        }
        try:
            razorpay_order = client.order.create(data=DATA)
            order.order_id = razorpay_order['id']
            order.save()
            return render(request, 'payment.html', {
                'order': order,
                'razorpay_order_id': razorpay_order['id'],
                'razorpay_key': "rzp_test_mock_key",
                'amount': DATA['amount']
            })
        except:
            order.status = 'paid'
            order.save()
            request.session['cart'] = {}
            return render(request, 'success.html', {'order': order})

    return render(request, 'checkout.html', {'total_price': total_price, 'cart_items': cart_items})

def payment_success(request):
    order_id = request.GET.get('order_id')
    order = get_object_or_404(Order, order_id=order_id)
    order.status = 'paid'
    order.payment_id = request.GET.get('payment_id', '')
    order.save()
    request.session['cart'] = {}
    return render(request, 'success.html', {'order': order})
