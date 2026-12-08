from django.contrib import admin
from django.urls import path, include
from budget import views

urlpatterns = [
    path("admin/", admin.site.urls),
    path("accounts/", include("django.contrib.auth.urls")),
    path("register/", views.register, name="register"),
    path("", views.dashboard, name="dashboard"),
    path("transactions/", views.transactions, name="transactions"),
    path("transactions/add/", views.add_transaction, name="add_transaction"),
    path("transactions/<int:pk>/edit/", views.edit_transaction, name="edit_transaction"),
    path("transactions/<int:pk>/delete/", views.delete_transaction, name="delete_transaction"),
    path("budget/", views.set_budget, name="set_budget"),
    path("savings/", views.savings, name="savings"),
    path("savings/add/", views.add_goal, name="add_goal"),
    path("savings/<int:pk>/edit/", views.edit_goal, name="edit_goal"),
    path("savings/<int:pk>/delete/", views.delete_goal, name="delete_goal"),
    path("sample-data/", views.sample_data, name="sample_data"),
]