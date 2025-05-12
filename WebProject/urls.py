from django.contrib import admin
from django.urls import path
from mainpage import views  # 앱에서 뷰 불러오기

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),  # 루트 경로 연결

    path('intro/', views.intro, name='intro'),
]
