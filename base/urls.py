from django.urls import path
from . import views

urlpatterns =[
    path("",views.home,name='home'),
    path('create_room/',views.create_room,name='create_room'),
    path('register_user/',views.register_user,name='register'),
    path("login_user/",views.login_view,name='login'),
    path('logout_user/',views.logout_view,name='logout'),
    path('room/<int:pk>/',views.room,name='room'),
    path('update_room/<int:pk>/',views.update_room,name='update'),
    path('delete_room/<int:pk>/',views.delete_room,name='delete'),
]