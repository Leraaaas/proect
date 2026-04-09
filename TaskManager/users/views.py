from django.contrib.auth.decorators import login_required
from django.shortcuts import render,redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib import messages
from django.contrib.auth.tokens import default_token_generator
from django.utils.http import urlsafe_base64_encode,urlsafe_base64_decode
from django.utils.encoding import force_bytes
from django.core.mail import send_mail
from django.conf import settings
from .forms import (
    UserRegisterForm,
    UserLoginForm,
    PasswordResetRequestForm,
    SetNewPasswordForm,
)
from .models import User
from django.utils.encoding import force_bytes,force_str


#vxod
def user_login(request):

    if request.method == 'POST':
        form = UserLoginForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data['email']
            password = form.cleaned_data['password']
            user = authenticate(request, username=email, password=password)
            if user:
                login(request, user)
                return redirect('task_list')
            else:
                messages.error(request, 'неверная почта или пароль')
    else:
        form = UserLoginForm()


    return render(request, 'users/login.html', {'form': form})

@login_required()
def user_logout(request):
    logout(request)
    return redirect('login')

#registr administrator
@login_required
def user_register(request):
    if not request.user.is_staff:
        messages.success(request, "только админ может создать пользователя")
        return redirect('task_list')

    if request.method == 'POST':
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "пользователь создан")
            return redirect('task_list')
    else:
        form = UserRegisterForm(request.POST)

    return render(request, 'users/register.html', {'form': form})

def password_reset_request(request):
    if request.method == 'POST':
        form = PasswordResetRequestForm(request.POST)
        if form.is_valid():
            email=form.cleaned_data['email']
            try:
                user=User.objects.get(email=email)
                uid=urlsafe_base64_encode(force_bytes(user.pk))
                token=default_token_generator.make_token(user)
                reset_link=request.build_absolute_uri(f"/reset_password/{uid}/{token}/")
                send_mail(
                    subject="сброс пароля",
                    message=f"перейдите по ссылке\n{reset_link}",
                    from_email=settings.DEFAULT_FROM_EMAIL,
                    recipient_list=[email],
                )

                messages.success(request, "ссылка для сброса пароля отправлена")
                return redirect('login')
            except User.DoesNotExist:
                messages.error(request, "пользователь с такой почтой не найден")
    else:
        form = PasswordResetRequestForm()

    return render(request, 'users/password_reset_confirm.html', {'form': form})



#new parol` ystanovka
def set_new_password(request, token, uidb64):
    try:
        uid=force_str(urlsafe_base64_decode(uidb64))
        user=User.objects.get(pk=uid)
    except (User.DoesNotExist, ValueError,TypeError, AttributeError,OverflowError):
        user = None

    if user is not None and default_token_generator.check_token(user, token):
        if request.method == 'POST':
            form = SetNewPasswordForm(request.POST)
            if form.is_valid():
                p1=form.cleaned_data['password1']
                p2=form.cleaned_data['password2']
            if p1 != p2:
                messages.error(request, 'пароль не совпадают')
            else:
                user.set_password(p1)
                user.save()
                messages.success(request, "пароль обновлен")
                return redirect('login')
        else:
            form = SetNewPasswordForm()

        return render(request, 'users/password_reset_confirm.html', {'form': form})

    messages.error(request,"ссылка недействительная или устарела")
    return redirect("login")