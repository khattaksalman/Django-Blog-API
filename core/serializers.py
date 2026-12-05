
from django.contrib.auth.models import User
from rest_framework import serializers
from .models import Post, Category
from .models import Post, Category, Comment
class RegisterSerializer(serializers.ModelSerializer):

    # Password response mein show nahi hoga
    password = serializers.CharField(write_only=True)

    # Confirm password field
    password2 = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ['username', 'email', 'password', 'password2']

    # Check email uniqueness
    def validate_email(self, value):
        if User.objects.filter(email=value).exists():
            raise serializers.ValidationError(
                "This email is already registered."
            )
        return value

    # Check both passwords
    def validate(self, data):
        if data['password'] != data['password2']:
            raise serializers.ValidationError({
                'password': 'Passwords do not match.'
            })

        return data

    # Create user with hashed password
    def create(self, validated_data):
        validated_data.pop('password2')

        user = User.objects.create_user(
            username=validated_data['username'],
            email=validated_data['email'],
            password=validated_data['password']
        )

        return user



class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'name']


class PostSerializer(serializers.ModelSerializer):
    author = serializers.ReadOnlyField(source='author.username')
    created_at = serializers.DateTimeField(
        format="%d %b %Y, %I:%M %p",
        read_only=True
    )
    
    updated_at = serializers.DateTimeField(
        format="%d %b %Y, %I:%M %p",
        read_only=True
    )
    
    class Meta:
        model = Post
        fields = [
            'id',
            'title',
            'content',
            'author',
            'category',
            'created_at',
            'updated_at',
        ]

        read_only_fields = [
            'id',
            'author',
            'created_at',
            'updated_at',
        ]

class CommentSerializer(serializers.ModelSerializer):
    author = serializers.ReadOnlyField(source='author.username')

    class Meta:
        model = Comment
        fields = [
            'id',
            'post',
            'author',
            'text',
            'created_at',
        ]

        read_only_fields = [
            'id',
            'post',
            'author',
            'created_at',
        ]        