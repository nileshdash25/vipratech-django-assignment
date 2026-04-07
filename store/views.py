import stripe
from django.conf import settings
from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse
from .models import Product, Order

# Setting up Stripe Secret Key
stripe.api_key = settings.STRIPE_SECRET_KEY

def index(request):
    products = Product.objects.all()
    # Sirf paid orders dikhayenge, latest pehle
    orders = Order.objects.filter(status='Paid').order_by('-created_at')
    return render(request, 'store/index.html', {'products': products, 'orders': orders})

def create_checkout_session(request, product_id):
    if request.method == 'POST':
        product = get_object_or_404(Product, id=product_id)
        quantity = int(request.POST.get('quantity', 1))

        # Stripe checkout session create karna
        session = stripe.checkout.Session.create(
            payment_method_types=['card'],
            line_items=[{
                'price_data': {
                    'currency': 'inr', # Agar stripe US ka hai toh 'usd' kar dena
                    'product_data': {
                        'name': product.name,
                    },
                    'unit_amount': int(product.price * 100), # Stripe paise/cents mein amount leta hai
                },
                'quantity': quantity,
            }],
            mode='payment',
            # Success pe hum session_id wapas bhejenge double-check karne ke liye
            success_url=request.build_absolute_uri(reverse('success')) + "?session_id={CHECKOUT_SESSION_ID}&product_id=" + str(product.id) + "&qty=" + str(quantity),
            cancel_url=request.build_absolute_uri(reverse('cancel')),
        )
        return redirect(session.url, code=303)
    return redirect('index')

def success(request):
    session_id = request.GET.get('session_id')
    product_id = request.GET.get('product_id')
    qty = request.GET.get('qty', 1)

    if session_id and product_id:
        # Stripe se check karenge ki payment sachi mein hui hai ya nahi
        session = stripe.checkout.Session.retrieve(session_id)
        if session.payment_status == 'paid':
            product = get_object_or_404(Product, id=product_id)
            
            # DOUBLE-SUBMIT PREVENTION: get_or_create use kiya hai. 
            # Agar user page refresh karega, toh duplicate order nahi banega.
            Order.objects.get_or_create(
                stripe_session_id=session_id,
                defaults={
                    'product': product,
                    'quantity': qty,
                    'total_price': product.price * int(qty),
                    'status': 'Paid'
                }
            )
    return redirect('index')

def cancel(request):
    return redirect('index')