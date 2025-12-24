from rest_framework import generics, permissions
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.status import HTTP_201_CREATED

from .models import Category, Post, Comment, Like
from .serializers import CategorySerializer, CommentSerializer, PostSerializer

class CategoryListView(generics.ListAPIView):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer

class PostListView(generics.ListAPIView):
    queryset = Post.objects.all().order_by('-created_at')
    serializer_class = PostSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

    def perform_create(self, serializer):
        serializer.save(author=self.request.user)

class PostDetailView(generics.RetrieveAPIView):
    queryset = Post.objects.all()
    serializer_class = PostSerializer

class CommentCreateView(generics.ListAPIView):
    serializer_class = CommentSerializer
    permission_classes = [permissions.IsAuthenticated]
    def perform_create(self, serializer):
        post_id = self.kwargs['post_id']
        post = Post.objects.get(id=post_id)
        serializer.save(author=self.request.user, post=post)


class LikeView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self,request,post_id):
        value = request.data.get('value')
        post = Post.objects.get(id=post_id)
        Like.objects.update_or_create(post=post, user=request.user, defaults={'value':value})
        return Response({'status': 'ok'}, status=HTTP_201_CREATED)