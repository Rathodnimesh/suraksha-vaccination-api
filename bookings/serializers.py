
import re

from rest_framework import serializers

from .models import Slot, Booking
from .pricing import calculate_amount


class SlotSerializer(serializers.ModelSerializer):

    seats_left = serializers.SerializerMethodField()

    class Meta:
        model = Slot
        fields = [
            'id',
            'title',
            'type',
            'date',
            'seats',
            'seats_left',
        ]

    def get_seats_left(self, obj):
        return obj.seats_left


class BookingSerializer(serializers.ModelSerializer):

    amount = serializers.DecimalField(
        max_digits=10,
        decimal_places=2,
        read_only=True
    )

    seats_left = serializers.SerializerMethodField()

    class Meta:
        model = Booking
        fields = [
            'id',
            'slot',
            'name',
            'phone',
            'qty',
            'home',
            'amount',
            'seats_left',
            'status',
            'created_at',
        ]

        read_only_fields = [
            'id',
            'created_at',
        ]

    def get_seats_left(self, obj):
        return obj.slot.seats_left

    def validate_phone(self, value):

        if not re.fullmatch(r'\d{10}', value):
            raise serializers.ValidationError(
                'Enter a 10-digit mobile number.'
            )

        return value

    def validate_qty(self, value):

        if value < 1:
            raise serializers.ValidationError(
                'Quantity must be at least 1.'
            )

        return value

    def validate(self, attrs):

        if self.instance is None:

            qty = attrs.get('qty')
            slot = attrs.get('slot')

            if qty > 4:
                raise serializers.ValidationError(
                    'At most 4 people per booking.'
                )

            if qty > slot.seats_left:
                raise serializers.ValidationError(
                    f'Only {slot.seats_left} seats left.'
                )

        return attrs

    def create(self, validated_data):

        slot = validated_data['slot']
        qty = validated_data['qty']
        home = validated_data['home']

        amount = calculate_amount(
            slot.type,
            qty,
            home
        )

        return Booking.objects.create(
            **validated_data,
            amount=amount
        )
