from django.urls import  path
from . import views

urlpatterns = [
   
    path('',  views.tweets, name='tweets'),
    path('create-tweet/',  views.create_tweet, name='create_tweet'),
    path('create-tweet/<int:tweet_id>/',  views.edit_tweet, name='edit_tweet'),
    path('tweet-detail/<int:tweet_id>/',  views.tweet_detail, name='tweet_detail'),
    path('delete-tweet/<int:tweet_id>/',  views.delete_tweet, name='delete_tweet'),
    
]
