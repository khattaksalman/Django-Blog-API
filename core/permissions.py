from rest_framework import permissions


class IsOwnerOrReadOnly(permissions.BasePermission):

    def has_object_permission(self, request, view, obj):

        # GET, HEAD, OPTIONS sab users ke liye allowed hain
        if request.method in permissions.SAFE_METHODS:
            return True

        # Edit/Delete sirf post ka author kar sakta hai
        return obj.author == request.user