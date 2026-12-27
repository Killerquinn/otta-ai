from rest_framework.permissions import BasePermission
from django.conf import settings
import secrets

class HasServiceToken(BasePermission):

    def has_permission(self, request, view):
        token = request.headers.get("X-Service-Token")
        expected = settings.SERVICE_TOKEN
        
        if not token or not expected:
            return False
        
        return secrets.compare_digest(token.encode(), expected.encode())
    