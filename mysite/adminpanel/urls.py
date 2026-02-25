from django.contrib import admin
from django.urls import path,include
from adminpanel import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('',views.adminpanel,name='adminpanel'),
    path('adminhome/',views.adminhome,name='adminhome'),
    path('adminsignup/',views.adminsignup,name='adminsignup'),
    
]


if settings.DEBUG:
    urlpatterns+=static(settings.MEDIA_URL,document_root = settings.MEDIA_ROOT)
