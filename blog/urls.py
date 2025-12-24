from django.urls import path
from .views import CategoryListView, PostListView, PostDetailView, CommentCreateView, LikeView

urlpatterns = [
    path('', CategoryListView.as_view(), name='category-list'),
    path('posts/', PostListView.as_view(), name='post-list'),
    path('posts/<int:pk>/', PostDetailView.as_view(), name='post-detail'),
    path('posts/<int:post_id>/comments/', CommentCreateView.as_view(), name='add-comment'),
    path('posts/<int:post_id>/likes/', LikeView.as_view(), name='like-post'),
]