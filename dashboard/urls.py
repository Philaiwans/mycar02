from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('Dashboard/', views.dashboard, name='dashboard'),
    path('upload/', views.upload_car_image, name='upload_license_plate'),
    path('upload-car/', views.upload_car_image, name='upload_car_image'),
    path('edit-plate/<int:plate_id>/', views.edit_plate_image, name='edit_plate_image'),
    path('delete-plate/<int:plate_id>/', views.delete_plate, name='delete_plate'),

]
