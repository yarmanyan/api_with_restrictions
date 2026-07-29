from django.contrib.auth.models import User
from rest_framework import serializers

from advertisements.models import Advertisement

from rest_framework import serializers
from django.contrib.auth import get_user_model
from .models import Advertisement, AdvertisementStatusChoices

User = get_user_model()


class UserSerializer(serializers.ModelSerializer):
    """Сериализатор для пользователя."""

    class Meta:
        model = User
        fields = ('id', 'username', 'first_name', 'last_name')


class AdvertisementSerializer(serializers.ModelSerializer):
    """Сериализатор для объявления."""
    creator = UserSerializer(read_only=True)

    class Meta:
        model = Advertisement
        fields = ('id', 'title', 'description', 'creator', 'status', 'created_at',)

    def create(self, validated_data):
        """Метод для создания — проставляем creator из request.user."""
        validated_data["creator"] = self.context["request"].user
        return super().create(validated_data)

    def validate(self, data):
        """
        Валидация при создании и обновлении.
        Проверяем, что у пользователя не больше 10 открытых объявлений.
        """
        # Проверка только при создании нового объявления
        if self.instance is None:  # это CREATE
            user = self.context["request"].user
            open_ads_count = Advertisement.objects.filter(
                creator=user,
                status=AdvertisementStatusChoices.OPEN
            ).count()

            if open_ads_count >= 10:
                raise serializers.ValidationError(
                    "У вас уже 10 открытых объявлений. Нельзя создать больше."
                )

        return data
