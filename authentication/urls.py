from django.urls import path
from .import views

urlpatterns=[
    path('',views.log_in,name='log'),
    path('register',views.register,name='reg'),
    path('logout',views.log_out,name='out')
]