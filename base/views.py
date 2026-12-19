from django.shortcuts import render,redirect, get_object_or_404
from products.models import ProductsModel, CategoryModel
from authen.views import pro_img, cart_count
from django.contrib.auth.decorators import login_required 
from django.contrib import messages

# Create your views here.
def home(request):
    prof_img = False
    trend = False
    offer = False
    cart_item = False
    if request.user.is_authenticated:
        prof_img = pro_img(request)
        cart_item = cart_count(request)
    if 'q' in request.GET:
        q = request.GET['q']
        all_products = ProductsModel.objects.filter(is_delete=False, is_available=True, pname__icontains=q,quantity__gte = 1).order_by('?')
        if all_products.count() == 0:
            messages.error(request, 'NO PRODUCTS..!')
    elif 'cat' in request.GET:
        cat = request.GET['cat']
        a = CategoryModel.objects.get(cname = cat)
        all_products = ProductsModel.objects.filter(category = a, is_delete = False, is_available = True,quantity__gte = 1)
        if all_products.count() == 0:
            messages.error(request, 'NO PRODUCTS..!')
    elif 'trend' in request.GET:
        all_products = ProductsModel.objects.filter(trending = True, is_delete = False, is_available = True,quantity__gte = 1)
        trend = True
        if all_products.count() == 0:
            messages.error(request, 'NO TRENDING PRODUCTS..!')
    elif 'offer' in request.GET:
        all_products = ProductsModel.objects.filter(offer = True, is_delete = False, is_available = True,quantity__gte = 1)
        offer = True
        if all_products.count() == 0:
            messages.error(request, 'NO OFFER PRODUCTS..!')  
    else:
        all_products = ProductsModel.objects.filter(is_delete=False,is_available=True,quantity__gte = 1).order_by('?')
    
    category = []
    for i in CategoryModel.objects.filter(is_delete = False):
        category.append(i.cname)
    return render(
        request, 
        'home.html',
        {
            'all_products':all_products,
            'prof_img':prof_img,
            'search':True, 
            'category':category, 
            'trend' : trend, 
            'offer' : offer,
            'cart_item' : cart_item
        })

    

@login_required(login_url='login_')
def view_prod(request,pk):
    prof_img = False
    cart_item = False
    if request.user.is_authenticated:
        prof_img = pro_img(request)
        cart_item = cart_count(request)
    product_detail = get_object_or_404(ProductsModel, id=pk)
    
    rel_prod = ProductsModel.objects.filter(category = product_detail.category, is_available = True, is_delete = False).exclude(id=pk).order_by('?')[:3]
    return render(request,'view_prod.html', {'product_detail' : product_detail, 'prof_img' : prof_img, 'rel_prod' : rel_prod, 'cart_item' : cart_item})