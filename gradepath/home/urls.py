from django.contrib.auth import views as auth
from django.urls import path
from . import views
urlpatterns = [
    path("", views.dashboard, name="dashboard"),
    path("edit/<int:pk>/", views.dashboard, name="edit"),
    path("delete/<int:pk>/", views.delete, name="delete"),
    path("export/", views.export_csv, name="export"),
    path("import/", views.import_csv, name="import"),
    path("register/", views.register, name="register"),
    path("login/", auth.LoginView.as_view(), name="login"),
    path("accounts/login/", auth.LoginView.as_view()),
    path("logout/", auth.LogoutView.as_view(), name="logout"),
]
