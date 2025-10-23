from django.urls import path
from . import views

urlpatterns = [
    path('', views.my_profile, name='my_profile'),
    path('edit/', views.edit_profile, name='edit_profile'),
    path('<str:username>/pins/', views.profile_pins, name='profile_pins'),
    path('<str:username>/saved/', views.profile_saved, name='profile_saved'),
    path('<str:username>/boards/', views.profile_boards, name='profile_boards'),
    path('<str:username>/', views.view_profile, name='view_profile'),  
    
]
