from rest_framework import permissions


class IsOwnerOrAdmin(permissions.BasePermission):
    """
    Custom permission: Only owners can edit/delete their tasks.
    Admins can do anything.
    """
    def has_object_permission(self, request, view, obj):
        # Safe methods: GET, HEAD, OPTIONS — allow
        if request.method in permissions.SAFE_METHODS:
            return True
        
        # Admin can do anything
        if request.user and request.user.is_staff:
            return True
        

        # Only owner can modify
        return obj.owner == request.user