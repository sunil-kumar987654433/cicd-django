from rest_framework.permissions import BasePermission, SAFE_METHODS
from django.shortcuts import render, redirect
from functools import wraps

class UserPermission(BasePermission):
    def has_permission(self, request, view):
        if not (request.user and request.user.is_authenticated)
            return False
        return True
      

    def has_object_permission(self, request, view, obj):
        if not (request.user and request.user.is_authenticated):
            return False
        return obj.user == request.user


def is_saler(view_func):
    @wraps(view_func)
    def _wrapped_view(request, *args, **kwargs):
        if request.user.is_authenticated and bool(getattr(request.user, 'is_saler', False)):
            return view_func(request, *args, **kwargs)
        
        return redirect("product:home-product")
    return _wrapped_view