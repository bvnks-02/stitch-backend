from rest_framework import permissions

class IsSuperuserOrReadOnly(permissions.BasePermission):
    """
    Object-level permission to only allow superusers to edit it.
    Assumes the model instance has an `owner` attribute.
    """

    def has_permission(self, request, view):
        # Read permissions are allowed to any request,
        # so we'll always allow GET, HEAD or OPTIONS requests.
        if request.method in permissions.SAFE_METHODS:
            return request.user and request.user.is_authenticated

        # Write permissions are only allowed to the superuser.
        return request.user and request.user.is_authenticated and request.user.role == 'superuser'
