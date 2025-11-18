from django.urls import path
from myapp import views

urlpatterns = [
    path('',views.home,name="myhome"),
    path('about/',views.about,name="myabout"),
    path('contact/',views.contact,name="mycontact"),
    path('services/',views.services,name="myservices"),
    path('gallery/',views.gallery,name="mygallery"),

]