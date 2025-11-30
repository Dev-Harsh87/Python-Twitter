from django.shortcuts import redirect, render
from .models import *
from .forms import *
from django.shortcuts import get_object_or_404
from django.contrib.auth.decorators import login_required

# Create your views here.


# This function use for only Fetch All Tweets from DataBase and render to tweets.html
def tweets(request):        
    tweets = Tweet.objects.all().order_by('-created_at')
    for tweet in tweets:
        print(tweet.title)
        
    return render(request, 'tweets.html' , {'show_navbar': True , 'tweets': tweets})

# This function use for fetch tweet detail and show to the user
def tweet_detail(request, tweet_id ):
    tweet = get_object_or_404(Tweet, id=tweet_id)
    return render(request, 'tweet_detail.html', {'tweet': tweet})

# This function use for create tweet 
@login_required
def create_tweet(request):
    if request.method == 'POST':
        form = TweetForm(request.POST, request.FILES)
        if form.is_valid():
            tweet = form.save(commit=False) # don't save to database yet
            tweet.user = request.user # assign the logged-in user as the tweet's author
            tweet.save() # now save to database
            return redirect('tweets')
    else:
        form = TweetForm()
    return render(request, 'create_tweet.html', {'form': form})

# This function use for the update the old tweet 
@login_required
def edit_tweet(request, tweet_id):
    tweet = get_object_or_404(Tweet, id=tweet_id, user = request.user) # only allow editing if the tweet belongs to the logged-in user and tweet exists 
    if request.method == 'POST':
        form = TweetForm(request.POST, request.FILES, instance=tweet) # bind form to existing tweet instance
        if form.is_valid():
            tweet = form.save(commit=False) # don't save to database yet
            tweet.user = request.user # assign the logged-in user as the tweet's author
            tweet.save() # now save to database
            return redirect('tweets')
    else:
        form = TweetForm(instance=tweet) # pre-fill form with existing tweet data use (instance=tweet)
    return render(request, 'create_tweet.html', {'form': form, 'tweet_id': tweet_id})

# This function use for the delete tweet
@login_required
def delete_tweet(request, tweet_id):
    tweet = get_object_or_404(Tweet, id=tweet_id, user=request.user) # only allow deletion if the tweet belongs to the logged-in user and tweet exists
    if request.method == 'POST':
        tweet.delete()
        return redirect('tweets')
    return render(request, 'delete_tweet.html', {'tweet': tweet})