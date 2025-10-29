from django.contrib import admin
from django.urls import path
from . import views
urlpatterns = [
    path("about",views.About),
    path("blog",views.Blog),
    path("contact",views.Contact),
    path("course",views.Course),
    #path("feature",views.Feature),
    path("index",views.Index),
    #path("team",views.Team),
    #path("testimonial",views.Testimonial),
    #path("404",views. _404),
    path("login",views.login_),
    path("register",views.register),
    path("forgot",views.forgot),
    path("newpassword",views.Newpassword),
    path("otp",views.Otp),
    path("dashboard",views.dashboard),
    path("logout",views.logout),
    path("dashboard_",views.dashboard_),
    path("dashboard_",views.dashboard_)
]