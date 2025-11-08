from .views import *
from django.urls import path

urlpatterns = [
    path('' , index , name='HOME'),
    path('about/', about, name='about'),
    path('company/' , company , name='company'),
    path('contact/' , contact , name='contact'),
    path('design/' , design , name='design'),
    path('news/' , news , name='news'),
]