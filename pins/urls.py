from django.urls import path
from django.shortcuts import redirect
from . import views
from boards import views as boards_views

def redirect_to_home(request):
    return redirect('home')

urlpatterns = [
    path('', views.register, name='register'),
    path('home/', views.home, name='home'),
    path('login/', views.login_user, name='login'),
    path('logout/', views.logout_user, name='logout'),

    # Boards URLs
    path('boards/', boards_views.boards_list, name='boards_list'),
    path('boards/create/', boards_views.create_board, name='create_board'),
    path('boards/<int:pk>/delete/', boards_views.delete_board, name='delete_board'),

    # Pins URLs
    path('pins/create/', views.create_pin, name='create_pin'),
    path('pins/<int:pk>/delete/', views.delete_pin, name='delete_pin'),
    path('pins/<int:pin_id>/', views.pin_detail, name='pin_detail'),
    path('pins/<int:pin_id>/add_comment/', views.add_comment, name='add_comment'),
    path('pins/<int:pin_id>/toggle_like/', views.toggle_like, name='toggle_like'),
    path('pins/<int:pin_id>/save/', views.save_pin, name='save_pin'),
]
