from django.contrib import admin
from django.urls import path, include
from django.shortcuts import redirect
urlpatterns = [
    path('admin/', admin.site.urls),
    path('contacts/', include('contacts.urls')),
    path('', lambda request: redirect('contacts/')),  # 루트로 오면 contacts로 리디렉트
]
