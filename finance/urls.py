from django.urls import path
from django.contrib.auth import views as auth
from . import views

urlpatterns = [
    path("", views.dashboard, name="dashboard"),
    path("add/", views.edit, name="add"),
    path("edit/<int:pk>/", views.edit, name="edit"),
    path("delete/<int:pk>/", views.delete, name="delete"),
    path("budget/", views.set_budget, name="budget"),
    path("register/", views.register, name="register"),
    path("login/", auth.LoginView.as_view(), name="login"),
    path("logout/", auth.LogoutView.as_view(), name="logout"),
]
