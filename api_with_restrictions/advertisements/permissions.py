from rest_framework import permissions


class IsAuthorOrReadOnly(permissions.BasePermission):
    """
    Разрешение: только автор может изменять или удалять объявление.
    """

    def has_object_permission(self, request, view, obj):
        # GET, HEAD, OPTIONS — разрешены всем (чтение)
        if request.method in permissions.SAFE_METHODS:
            return True

        # Изменение и удаление — только автору
        return obj.creator == request.user

