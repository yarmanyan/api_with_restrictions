from rest_framework import viewsets, permissions
from rest_framework.throttling import UserRateThrottle, AnonRateThrottle
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import OrderingFilter
from .models import Advertisement
from .serializers import AdvertisementSerializer
from .filters import AdvertisementFilter
from .permissions import IsAuthorOrReadOnly


class AdvertisementViewSet(viewsets.ModelViewSet):
    """ViewSet для объявлений."""

    queryset = Advertisement.objects.all()
    serializer_class = AdvertisementSerializer

    # Настройка фильтрации
    filter_backends = [DjangoFilterBackend, OrderingFilter]
    filterset_class = AdvertisementFilter
    ordering_fields = ['created_at']  # сортировка по дате
    ordering = ['-created_at']  # по умолчанию — сначала новые

    # Настройка прав доступа
    permission_classes = [IsAuthorOrReadOnly]

    def get_permissions(self):
        """
        Получение прав для действий.
        - Создание (create) — только авторизованные пользователи.
        - Обновление/удаление — только автор.
        """
        if self.action in ["create"]:
            return [permissions.IsAuthenticated()]
        return super().get_permissions()
