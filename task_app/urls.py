# from django.urls import path
# from .  import views

# urlpatterns=[
#     path('add',views.add , name='add'),
#     path('',views.view, name='view'),

# ]
from django.urls import path
from . import views

urlpatterns = [
    path('add/', views.add, name='add'),      
    path('view/', views.view, name='view'),   
]
