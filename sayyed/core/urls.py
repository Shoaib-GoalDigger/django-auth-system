from django.urls import path
from .views import signup_view , login_view , dashboard_view ,base_view

urlpatterns = [
    path('', base_view, name='base'),
    path('signup/', signup_view, name='signup'),
    path('login/', login_view, name='login'),
    path('dashboard/', dashboard_view, name='dashboard'),
]
