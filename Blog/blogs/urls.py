# blogs/urls.py
from django.urls import path
from . import views
from .views import EditPostView
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('', views.home, name='home'),
    path('new/', views.new_post, name='new_post'),
    path('edit/<int:pk>/', EditPostView.as_view(), name='edit_post'),
    
    # 登录视图
    path('login/', auth_views.LoginView.as_view(
        template_name='registration/login.html',
        redirect_authenticated_user=True
    ), name='login'),
    
    # 退出视图 - 确保正确配置
    path('logout/', auth_views.LogoutView.as_view(
        template_name='registration/logged_out.html'
    ), name='logout'),
]