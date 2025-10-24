# users/views.py

from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .forms import UserRegisterForm, UserUpdateForm, ProfileUpdateForm

# --- Registro ---
def register_view(request):
    if request.method == 'POST':
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Usuario creado correctamente. ¡Ahora puedes iniciar sesión!')
            return redirect('login:login')
    else:
        form = UserRegisterForm()
    return render(request, 'login/register.html', {'form': form})


# --- Login ---
def login_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('nomina:home')  # ✅ CORREGIDO
        else:
            messages.error(request, 'Usuario o contraseña incorrectos.')
    return render(request, 'login/login.html')

# --- Logout ---
def logout_view(request):
    logout(request)
    return redirect('login:login')  # ✅ CORREGIDO

# --- Perfil ---
@login_required
def profile_view(request):
    from django.shortcuts import render, redirect
    from django.contrib import messages
    from .forms import UserUpdateForm, ProfileUpdateForm

    if request.method == 'POST':
        u_form = UserUpdateForm(request.POST, instance=request.user)
        p_form = ProfileUpdateForm(request.POST, request.FILES, instance=request.user.profile)

        if u_form.is_valid() and p_form.is_valid():
            u_form.save()
            p_form.save()
            messages.success(request, 'Tu perfil ha sido actualizado.')
            # 🔹 Redirige directamente al menú principal
            return redirect('nomina:home')
    else:
        u_form = UserUpdateForm(instance=request.user)
        p_form = ProfileUpdateForm(instance=request.user.profile)

    return render(request, 'login/profile.html', {
        'u_form': u_form,
        'p_form': p_form
    })
