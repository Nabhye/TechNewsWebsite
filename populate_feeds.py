"""
Initial data script to populate RSS feeds in database
Run this via: python manage.py shell < populate_feeds.py
"""

from news.models import RSSFeed

# List of popular tech news RSS feeds
TECH_RSS_FEEDS = [
    {
        "name": "Hacker News",
        "url": "https://news.ycombinator.com/rss"
    },
    {
        "name": "TechCrunch",
        "url": "https://techcrunch.com/feed/"
    },
    {
        "name": "The Verge",
        "url": "https://www.theverge.com/rss/index.xml"
    },
    {
        "name": "ArsTechnica",
        "url": "https://feeds.arstechnica.com/arstechnica/index"
    },
    {
        "name": "WIRED",
        "url": "https://www.wired.com/feed/rss"
    },
    {
        "name": "MIT News",
        "url": "http://news.mit.edu/rss/news-rss.xml"
    },
    {
        "name": "Slashdot",
        "url": "https://slashdot.org/index.rss"
    },
    {
        "name": "Engadget",
        "url": "https://www.engadget.com/rss.xml"
    },
]

print("Adding tech RSS feeds...")
for feed_data in TECH_RSS_FEEDS:
    feed, created = RSSFeed.objects.get_or_create(
        name=feed_data['name'],
        defaults={'url': feed_data['url'], 'is_active': True}
    )
    if created:
        print(f"✓ Added: {feed.name}")
    else:
        print(f"✗ Already exists: {feed.name}")

print(f"\nTotal feeds: {RSSFeed.objects.count()}")
print("Next, run: python manage.py fetch_feeds")
