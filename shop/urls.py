from django.urls import path
from shop.views import  home,about, name_view, age_view, my_location
urlpatterns = [
    path('home/',home,),
    path('about/',about),
    path('hello/<str:name>',name_view),
    path('age/<int:age>/',age_view),
    path('location/<str:location>/',my_location)
]