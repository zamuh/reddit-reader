import praw

# Reddit API credentials
reddit = praw.Reddit(
    client_id="-----------------",
    client_secret="----------------------",
    user_agent="Zahbot/1.0"
)

# Read-only script - only fetches public posts
def get_posts(subreddit_name="AskReddit", limit=10):
    subreddit = reddit.subreddit(subreddit_name)
    for post in subreddit.hot(limit=limit):
        print(f"Title: {post.title}")
        print(f"Score: {post.score}")
        print("---")

if __name__ == "__main__":
    get_posts()
