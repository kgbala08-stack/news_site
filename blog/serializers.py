from django.contrib.admindocs.views import user_has_model_view_permission
from rest_framework import serializers
from django.contrib.auth.models import User
from .models import Category, Post, Comment, Like

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ('id', 'username')


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ('id', 'name')


class CommentSerializer(serializers.ModelSerializer):
    author = UserSerializer(read_only=True)
    class Meta:
        model = Comment
        fields = ('id', 'author', 'text', 'created_at')


class PostSerializer(serializers.ModelSerializer):
    author = UserSerializer(read_only=True)
    comments = CommentSerializer(many=True, read_only=True)
    likes_count = serializers.SerializerMethodField()
    dislikes_count = serializers.SerializerMethodField()

    class Meta:
        model = Post
        fields = [
            'id',
            'title',
            'content',
            'created_at',
            'author',
            'category',
            'is_main',
            'comments',
            'likes_count',
            'dislikes_count',
        ]
        def get_likes_count(self, obj):
            return obj.likes.filter(value = True).count()
        def get_dislikes_count(self, obj):
            return obj.dislikes.filter(value = False).count()