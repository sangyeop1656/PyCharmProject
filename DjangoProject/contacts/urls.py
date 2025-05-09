from django.urls import path
from . import views
app_name = 'contacts'
urlpatterns = [
    path('', views.index, name='index'),
    path('add/', views.add_contact, name='add_contact'),
    path('<int:contact_id>/', views.detail, name='detail'),
    path('<int:contact_id>/delete/', views.delete_contact, name='delete_contact'),

]