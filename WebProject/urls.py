from django.contrib import admin
from django.urls import path
from django.contrib.auth import views as auth_views
from mainpage import views
from mainpage.forms import CustomLoginForm  # ← 커스텀 로그인 폼 임포트
urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),
    path('intro/', views.intro, name='intro'),
    path('signup/', views.signup_view, name='signup'),
    # 로그인/로그아웃 기능 추가
    path('login/', auth_views.LoginView.as_view(
        template_name='mainpage/login.html',
        authentication_form=CustomLoginForm  # ← 라벨 바꾸는 핵심!
    ), name='login'),

    path('logout/', auth_views.LogoutView.as_view(next_page='/'), name='logout'),
]
