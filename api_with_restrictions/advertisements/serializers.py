from rest_framework import serializers
from django.contrib.auth import get_user_model
from .models import Advertisement, AdvertisementStatusChoices

User = get_user_model()


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ('id', 'username', 'first_name', 'last_name')


class AdvertisementSerializer(serializers.ModelSerializer):
    creator = UserSerializer(read_only=True)

    class Meta:
        model = Advertisement
        fields = ('id', 'title', 'description', 'creator', 'status', 'created_at',)

    def create(self, validated_data):
        validated_data["creator"] = self.context["request"].user
        return super().create(validated_data)

    def validate(self, data):
        """
        Валидация: проверяем, что у пользователя не больше 10 открытых объявлений.
        """
        user = self.context["request"].user
        status = data.get('status')

        # Проверяем только если статус OPEN
        if status == AdvertisementStatusChoices.OPEN:
            # Считаем открытые объявления пользователя
            open_ads_count = Advertisement.objects.filter(
                creator=user,
                status=AdvertisementStatusChoices.OPEN
            ).count()

            # Если это обновление, не считаем текущее объявление
            if self.instance and self.instance.status == AdvertisementStatusChoices.OPEN:
                open_ads_count -= 1

            if open_ads_count >= 10:
                raise serializers.ValidationError(
                    "У вас уже 10 открытых объявлений. Нельзя создать или открыть ещё одно."
                )

        return data
