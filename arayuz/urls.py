from django.contrib import admin
from django.urls import path
from panel import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.ana_panel, name='ana_panel'),
    path('api/sensor/', views.api_sensor_veri_al, name='api_sensor'), # YENİ IoT KAPISI
]