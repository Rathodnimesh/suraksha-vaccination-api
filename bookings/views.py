
from django.db.models import Sum, Count
from rest_framework import viewsets, filters
from rest_framework.permissions import IsAdminUser, AllowAny
from rest_framework.views import APIView
from rest_framework.response import Response

from .pagination import SlotPagination
from .models import Slot, Booking
from .serializers import SlotSerializer, BookingSerializer


class SlotViewSet(viewsets.ModelViewSet):

    pagination_class = SlotPagination
    serializer_class = SlotSerializer
    filter_backends = [filters.OrderingFilter]
    ordering_fields = ['seats', 'date']
    ordering = ['date', 'id']

    def get_queryset(self):
        queryset = Slot.objects.all()

        slot_type = self.request.query_params.get('type')

        if slot_type:
            queryset = queryset.filter(type=slot_type)

        return queryset

    def get_permissions(self):
        if self.action in ['list', 'retrieve']:
            return [AllowAny()]

        return [IsAdminUser()]


class BookingViewSet(viewsets.ModelViewSet):

    queryset = Booking.objects.all().order_by('id')
    serializer_class = BookingSerializer

    def get_authenticators(self):
        if getattr(self, 'action', None) == 'create':
            return []

        return super().get_authenticators()

    def get_permissions(self):
        if self.action == 'create':
            return [AllowAny()]

        return [IsAdminUser()]

    def partial_update(self, request, *args, **kwargs):

        booking = self.get_object()

        new_status = request.data.get('status')

        if new_status == 'cancelled':

            booking.status = 'cancelled'
            booking.save()

            serializer = self.get_serializer(booking)

            return Response(serializer.data)

        return super().partial_update(
            request, *args, **kwargs
        )


class SummaryView(APIView):

    permission_classes = [IsAdminUser]

    def get(self, request):

        total = Booking.objects.filter(
            status='booked'
        ).aggregate(
            total=Sum('amount')
        )['total'] or 0

        by_type = []

        for vaccine_type, label in Slot.TYPE_CHOICES:

            data = Booking.objects.filter(
                status='booked',
                slot__type=vaccine_type
            ).aggregate(
                bookings=Count('id'),
                revenue=Sum('amount')
            )

            by_type.append({
                'type': vaccine_type,
                'bookings': data['bookings'],
                'revenue': data['revenue'] or 0
            })

        return Response({
            'total': total,
            'by_type': by_type
        })
