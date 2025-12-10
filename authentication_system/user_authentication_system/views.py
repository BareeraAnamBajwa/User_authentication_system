from django.shortcuts import render, redirect
from django.contrib.auth.hashers import make_password, check_password
from .forms import Singupform
from .models import User

# 1. Home Page
def home_view(request):
    return render(request, "user_authentication_system/home.html")

# 2. Signup View
def singup_view(request):
    message = ""
    if request.method == 'POST':
        form = Singupform(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            # Password hashing for custom User model
            user.password = make_password(form.cleaned_data['password'])
            user.save()
            return redirect('login')
        else:
            message = "Please correct the errors below."
            print(form.errors)  # Debug: console me errors dikhenge
    else:
        form = Singupform()

    return render(request, "user_authentication_system/signup.html", {"form": form, "message": message})

# 3. Login View
def login_view(request):
    message = ""
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        try:
            user_obj = User.objects.get(username=username)
            # Check hashed password
            if check_password(password, user_obj.password):
                request.session["user_id"] = user_obj.id
                return redirect("profile")
            else:
                message = "Invalid username or password"
        except User.DoesNotExist:
            message = "Invalid username or password"

    return render(request, "user_authentication_system/login.html", {"message": message})

# 4. Logout View
def logout_view(request):
    request.session.flush()
    return redirect("login")

# 5. Profile View
def profile_view(request):
    user_id = request.session.get("user_id")
    if not user_id:
        return redirect("login")

    try:
        user_obj = User.objects.get(id=user_id)
    except User.DoesNotExist:
        return redirect("login")

    return render(request, "user_authentication_system/profile.html", {"user": user_obj})
