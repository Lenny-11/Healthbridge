
from django.contrib import admin
from django.urls import path,include
from  myapp import views

urlpatterns = [
    path('admin/', admin.site.urls),

    path('',views.home, name='home'),
    
    path('starter/',views.start, name='start'),

    path('about/',views.about, name='about'),

    path('appointment/',views.appointment, name='appointment'),

    path('show/',views.show, name='show'),

     path('delete/<int:id>/',views.delete),

     path('edit/<int:id>/',views.edit),



]
