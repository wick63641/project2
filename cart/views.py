from django.shortcuts import render,redirect,get_object_or_404
from products.models import ProductsModel
from .models import CartModel
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from authen.views import pro_img, cart_count

# Create your views here.


@login_required(login_url='login_')
def add_to_cart(request,pk):
    cart_prod = get_object_or_404(ProductsModel, id=pk)
    try:
        cart_value = CartModel.objects.get(product = cart_prod, user = request.user)
        if cart_prod.quantity >= 1:
            cart_value.cquantity += 1
            cart_value.total_price += cart_value.product.price 
            cart_value.save()
            messages.success(request, 'Quantity of product is increased..!')
            return redirect('home')
        else:
            messages.error(request,'No Stock')
            return redirect('home')
    except:
        if cart_prod.quantity >= 1:
            CartModel.objects.create(
                product=cart_prod,
                user=request.user,
                total_price=cart_prod.price
            )
            messages.success(request, 'Product added to cart!')
    return redirect('home')

@login_required(login_url='login_')
def cart_page(request):
    cart_item = cart_count(request)
    cart_products = CartModel.objects.filter(user=request.user)
    TA = 0
    for i in cart_products:
        TA += i.total_price
    return render(request,'cart_page.html',{'cart_products' : cart_products, 'TA' : TA, 'cart_item' : cart_item})

def remove_cart(request,pk):
    get_object_or_404(CartModel, id=pk).delete()
    messages.success(request, 'Item removed successfully..!')
    return redirect('cart_page')

def plus(request,pk):
    cart_prod = get_object_or_404(CartModel, id=pk)
    if cart_prod.cquantity < cart_prod.product.quantity:
        cart_prod.cquantity += 1
        cart_prod.total_price += cart_prod.product.price
        cart_prod.save()
        messages.success(request, 'cart product quantity increassed')
        return redirect('cart_page')
    else:
        messages.error(request,'No Stock')
        return redirect('cart_page')

def minus(request,pk):
    cart_prod = get_object_or_404(CartModel, id=pk)
    if cart_prod.cquantity > 1:
        cart_prod.cquantity -= 1
        cart_prod.total_price -= cart_prod.product.price
        cart_prod.save()
        messages.success(request, 'cart product quantity decresed')
        return redirect('cart_page')
    else:
        cart_prod.delete()
        messages.success(request, 'cart product removed')
        return redirect('cart_page')