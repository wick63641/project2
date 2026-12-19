from django.shortcuts import render,redirect,get_object_or_404
from .forms import AddressForm
from authen.views import cart_count
from django.contrib import messages
from .models import AddressModel, OrderModel, OrderItemModel
from cart.models import CartModel

# Create your views here.
def add_address(request):
    cart_item = cart_count(request)
    if request.method == 'POST':
        form = AddressForm(request.POST)
        if form.is_valid():
            form_data = form.save(commit=False)
            form_data.user = request.user
            if form_data.is_default:
                AddressModel.objects.filter(
                    user=request.user,
                    is_default=True
                ).update(is_default=False)
            form_data.save()
            messages.success(request, 'Address added Successfully..!')
            return redirect('address_page')
    else:
        form = AddressForm()
    return render(request,'add_address.html',{'form' : form, 'cart_item' : cart_item})

def address_page(request):
    cart_item = cart_count(request)
    user_address = AddressModel.objects.filter(user = request.user)
    return render(request, 'address_page.html', {'cart_item' : cart_item, 'user_address' : user_address})

def address_remove(request,pk):
    get_object_or_404(AddressModel, id=pk).delete()
    messages.success(request,'Address Removed Successfully..!')
    return redirect('address_page')

def update_address(request,pk):
    user_address = get_object_or_404(AddressModel, id=pk)
    if request.method == 'POST':
        form = AddressForm(request.POST, instance=user_address)
        if form.is_valid():
            form_data = form.save(commit=False)
            form_data.user = request.user
            if form_data.is_default:
                AddressModel.objects.filter(
                    user=request.user,
                    is_default=True
                ).update(is_default=False)
            form_data.save()
            messages.success(request,'Address Updated Successfully..!')
            return redirect('address_page')
    else:
        form = AddressForm(instance=user_address)
    return render(request, 'update_address.html',{'form' : form})

def check_out(request):
    if CartModel.objects.filter(user = request.user).count() >= 1:
        cart_item = cart_count(request)
        address_list = AddressModel.objects.filter(user = request.user)
        cart_value = CartModel.objects.filter(user = request.user)
        total_amount = sum(i.total_price for i in cart_value)
        return render(request,'check_out.html', {'cart_item' : cart_item, 'address_list' : address_list, 'cart_value' : cart_value, 'total_amount' : total_amount})
    else:
        messages.error(request, 'no products in cart')
        return redirect('cart_page')

def place_order(request):
    if request.method == 'POST':
        selected_address = request.POST.get('selected_address')
        if selected_address:
            user_address = get_object_or_404(AddressModel,id = selected_address)
        else:
            try:
                user_address = AddressModel.objects.get(user = request.user, is_default=True)
            except:
                messages.error(request, 'Create a address first..!')
                return redirect('check_out')
        cart_value = CartModel.objects.filter(user = request.user)
        total_amount = sum(i.total_price for i in cart_value)

        items = OrderModel.objects.create(
            user = request.user,
            address = user_address,
            total_amount = total_amount
        )
        
        for i in cart_value:
            OrderItemModel.objects.create(
                order = items,
                product = i.product,
                price = i.total_price,
                quantity = i.cquantity
            )
            if i.product.quantity >= 1:
                i.product.quantity -= i.cquantity
                i.product.save()
            else:
                i.product.is_available = False
                i.product.save()
        cart_value.delete()
        messages.success(request, 'Orders placed successfully..!')
        return redirect('order_success',items.id)
    return redirect('order_success', items.id)

def order_success(request,pk):
    order = OrderModel.objects.get(id=pk)
    return render(request, 'order_success.html', {'order' : order})

def order_details(request,pk):
    order_det = OrderItemModel.objects.filter(order=pk)
    return render(request, 'order_details.html',{'order_det' : order_det})

def orders_page(request):
    cart_item = cart_count(request)
    all_orders = OrderModel.objects.filter(user = request.user)
    return render(request,'orders_page.html', {'cart_item': cart_item, 'all_orders' : all_orders})
