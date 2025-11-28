from django.urls import path,include
from rest_framework.routers import DefaultRouter
from .views import BookViewSet

route=DefaultRouter()
route.register(r'books',BookViewSet)

urlpatterns=[
    path('',include(route.urls))
]
