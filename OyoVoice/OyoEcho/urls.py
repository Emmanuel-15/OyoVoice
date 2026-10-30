from django.urls import path
from . import views

urlpatterns=[
    path('', views.home, name='home'),

    path('achievements/<int:pk>/', views.achievement_details, name='achievement_details'),

    path("sectors/<str:category>/",
    views.sector_view,
    name="sector"),

    path("achievements/", views.achievement, name="achievement"),
]