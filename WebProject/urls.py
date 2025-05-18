from django.contrib import admin
from django.urls import path
from django.contrib.auth import views as auth_views
from mainpage import views
from mainpage.forms import CustomLoginForm

urlpatterns = [
    # 관리자 페이지
    path('admin/', admin.site.urls),

    # 로그인
    path('login/', auth_views.LoginView.as_view(
        template_name='mainpage/login.html',
        authentication_form=CustomLoginForm
    ), name='login'),

    # 회원가입
    path('signup/', views.signup_view, name='signup'),

    # 로그아웃 (로그아웃 후 login 페이지로 이동)
    path('logout/', auth_views.LogoutView.as_view(
        next_page='login'
    ), name='logout'),

    # 로그인 후 메인 페이지
    path('home/', views.home, name='home'),

    # 🔹 추가: intro 페이지 연결
    path('intro/', views.intro, name='intro'),

    # 루트 접속 시 → 로그인 페이지로 리디렉션
    path('', auth_views.LoginView.as_view(
        template_name='mainpage/login.html',
        authentication_form=CustomLoginForm
    ), name='root_login'),
]
