from django.urls import path
from . import views
app_name = 'helps'
urlpatterns = [
    path('', views.help_view, name='help_view'),
]