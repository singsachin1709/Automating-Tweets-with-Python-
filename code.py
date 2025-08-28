import tweepy

# Replace these with your credentials
API_KEY = "YOUR_API_KEY"
API_SECRET = "YOUR_API_SECRET"
ACCESS_TOKEN = "YOUR_ACCESS_TOKEN"
ACCESS_TOKEN_SECRET = "YOUR_ACCESS_TOKEN_SECRET"

# Authenticate with Twitter
auth = tweepy.OAuth1UserHandler(API_KEY, API_SECRET, ACCESS_TOKEN, ACCESS_TOKEN_SECRET)
api = tweepy.API(auth)

# Your tweet text
tweet_text = "🚀 Hello Twitter! This post was made using Python & Tweepy. #Python #Automation"

try:
    api.update_status(tweet_text)
    print("✅ Tweet posted successfully!")
except Exception as e:
    print("❌ Error:", e)
