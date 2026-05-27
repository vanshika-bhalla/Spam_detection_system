from django.contrib import admin
from django.urls import path
from home import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path("",views.index, name='home'),
    path('checker/', views.checker, name='checker'),
    path('contact/', views.contact, name='contact'),
]