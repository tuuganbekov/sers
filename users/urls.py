from django.urls import path, include
from rest_framework.routers import DefaultRouter

from .views import get_create_users, detail_users, UserAPIView, UserDetailAPIView, UserViewSet


router = DefaultRouter()
router.register("vs", UserViewSet)


urlpatterns = [
    path('', get_create_users),
    path('<int:pk>/', detail_users),
    path('class/', UserAPIView.as_view()),
    path('class/<int:pk>/', UserDetailAPIView.as_view()),
    path("", include(router.urls))
]