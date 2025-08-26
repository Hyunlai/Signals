from django.urls import path
from .views import TweetListView, TweetDetailView, TweetCreateView, tweets_home
from . import views

urlpatterns = [
    path('home/', views.tweets_home, name='tweets_home'),
    path('create/', TweetCreateView.as_view(), name='create_tweet'),
    path('list/', TweetListView.as_view(), name='list_view'),
    path('<int:pk>/', TweetDetailView.as_view(), name='detail_view'),
]
