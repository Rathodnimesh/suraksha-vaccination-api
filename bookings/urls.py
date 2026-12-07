
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from rest_framework.authtoken.views import obtain_auth_token

from .views import SlotViewSet, BookingViewSet, SummaryView

router = DefaultRouter()
router.register('slots', SlotViewSet, basename='slots')
router.register('bookings', BookingViewSet, basename='bookings')

urlpatterns = [
    path('token/', obtain_auth_token, name='api-token'),
    path('api/v1/', include(router.urls)),
    path('api/v1/summary/', SummaryView.as_view(), name='summary'),
]
