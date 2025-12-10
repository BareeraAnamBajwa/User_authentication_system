from django.contrib import admin
from django.urls import path
from.views import singup_view, login_view, logout_view,profile_view,home_view

urlpatterns = [
    path("home/",home_view, name= "home"),
    path("singup/",singup_view, name= "singup"),
    path("login/",login_view,name="login"),
    path("logout/",logout_view,name= "logout"),
    path("profile/",profile_view, name= "profile"),
]
