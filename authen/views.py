from django.shortcuts import render, redirect,get_object_or_404
from .forms import RegisterForm
from django.contrib import messages
from .models import ProfileImage
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth import login, logout, get_user
from django.contrib.auth.models import User
from .forms import ResetPasswordForm, ForgotPasswordForm, NewPasswordForm
from cart.models import CartModel

# Create your views here.
def pro_img(request):
    return get_object_or_404(ProfileImage, user=request.user)

def cart_count(request):
    return CartModel.objects.filter(user = request.user).count()

def register(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user_obj = form.save()
            ProfileImage.objects.create(
                user = user_obj
            )
            messages.success(request, 'Register Sucessfully..!')
            return redirect('login_')
    else:
        form = RegisterForm()
    return render(request,'register.html', {'form' : form})   

def login_(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, request.POST)
        if form.is_valid():
            user_obj = form.get_user()
            login(request, user_obj)
            messages.success(request,'Login Successfull..!')
            return redirect('home')
    else:        
        form = AuthenticationForm()
    return render(request, 'login_.html',{'form' : form})

def logout_(request):
    logout(request)
    messages.success(request,'Logout Successfull..!')
    return redirect('login_')

def reset_password(request):
    if request.method == 'POST':
        form = ResetPasswordForm(request.POST)
        if form.is_valid():
            old_pasw = form.cleaned_data['old_pasw']
            new_pasw = form.cleaned_data['new_pasw']
            user_obj = request.user
            
            if not user_obj.check_password(old_pasw):
                messages.error(request, 'Old password is wrong!')
                return redirect('reset_password')
            
            if user_obj.check_password(new_pasw):
                messages.error(request, 'New password should not be the old password')
                return redirect('reset_password')
           
            user_obj.set_password(new_pasw)
            user_obj.save()
            messages.success(request, 'Password changed successfully!')
            return redirect('login_')
    else:
        form = ResetPasswordForm()
    return render(request,'reset_password.html',{'form': form})
    
    
def forgot_password(request):
    if request.method == 'POST':
        if 'uname' in request.POST:
            form = ForgotPasswordForm(request.POST)
            if form.is_valid():
                uname = form.cleaned_data['uname']
                try:
                    u = User.objects.get(username=uname)
                    request.session['forgot_user_id'] = u.id
                    return render(request, 'forgot_password.html', {'new': True})
                except User.DoesNotExist:
                    messages.error(request, 'Username does not exist!')
        elif 'new_pasw' in request.POST:
            form = NewPasswordForm(request.POST)
            if form.is_valid():
                new_pasw = form.cleaned_data['new_pasw']
                user_id = request.session.get('forgot_user_id')
                if not user_id:
                    return redirect('forget_password')
                u = User.objects.get(id=user_id)
                if u.check_password(new_pasw):
                    messages.error(request, 'New password is matching with the old password!')
                    return redirect('forget_password')
                u.set_password(new_pasw)
                u.save()
                request.session.pop('forgot_user_id', None)
                messages.success(request, 'Password changed successfully!')
                return redirect('login_')
    else:
        form = ForgotPasswordForm()
    return render(request, 'forgot_password.html', {'form': form})
    
def profile(request):
    prof_img = pro_img(request)
    cart_item = cart_count(request)
    return render(request, 'profile.html', {'prof_img' : prof_img, 'cart_item' : cart_item})



def update(request):
    user_obj = get_object_or_404(User,username = request.user)
    pro = get_object_or_404(ProfileImage, user = request.user)
    if request.method == 'POST':
        fname = request.POST['fname']
        lname = request.POST['lname']
        email = request.POST['email']
        pic = request.FILES.get('pic')
        user_obj.first_name = fname
        user_obj.last_name = lname
        user_obj.email = email
        pro.profile_image = pic if pic else pro.profile_image
        pro.save()  
        user_obj.save()
        messages.success(request,'Profile updated successfully')
        return redirect('profile')
    prof_img = pro_img(request)
    cart_item = cart_count(request)
    return render(request, 'update.html', {'prof_img' : prof_img, 'cart_item' : cart_item})