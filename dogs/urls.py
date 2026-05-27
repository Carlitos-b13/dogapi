from django.urls import path
from . import views

urlpatterns = [
    path('dogs/', views.get_dogs),
    path('dogs/<int:id>/', views.get_dog),
    path('dogs/breed/<str:breed>/', views.dogs_by_breed),
    path('dogs/search/<str:name>/', views.search_dogs),
    path('dogs/adoptable/', views.adoptable_dogs),
    path('dogs/high-energy/', views.high_energy_dogs),
]