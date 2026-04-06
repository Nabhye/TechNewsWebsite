# Tech News Website

A Django-based website that fetches and displays the latest technology news from RSS feeds.

## Features

- Fetches news from multiple tech RSS feeds
- Displays articles in an attractive grid layout
- Pagination (20 articles per page)
- Filter articles by source
- Responsive design
- Django admin interface for managing feeds and articles

## Project Structure

```
tech-news-website/
├── manage.py                    # Django management script
├── requirements.txt             # Python dependencies
├── db.sqlite3                   # SQLite database (created after migration)
├── tech_news/                   # Main Django project settings
│   ├── settings.py              # Django settings
│   ├── urls.py                  # URL routing
│   └── wsgi.py                  # WSGI application
├── news/                        # News app
│   ├── models.py                # Database models (RSSFeed, NewsItem)
│   ├── views.py                 # View functions
│   ├── urls.py                  # App URLs
│   ├── admin.py                 # Django admin configuration
│   └── management/
│       └── commands/
│           └── fetch_feeds.py   # Command to fetch RSS feeds
└── templates/                   # HTML templates
    ├── base.html                # Base template with styling
    └── news/
        └── homepage.html        # Homepage template
```

## Installation & Setup

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Create Database & Run Migrations

```bash
python manage.py migrate
```

### 3. Create Django Admin User (Optional)

```bash
python manage.py createsuperuser
```

### 4. Add RSS Feeds

You can add RSS feeds either via Django admin or by creating them directly:

**Via Django Admin:**
1. Start the development server: `python manage.py runserver`
2. Go to `http://localhost:8000/admin/`
3. Add feeds through the RSSFeed section

**Via Django Shell:**
```bash
python manage.py shell
```

Then in the shell:
```python
from news.models import RSSFeed

# Add tech news feeds
feeds_to_add = [
    {"name": "Hacker News", "url": "https://news.ycombinator.com/rss"},
    {"name": "TechCrunch", "url": "https://techcrunch.com/feed/"},
    {"name": "The Verge", "url": "https://www.theverge.com/rss/index.xml"},
    {"name": "ArsTechnica", "url": "https://feeds.arstechnica.com/arstechnica/index"},
    {"name": "WIRED", "url": "https://www.wired.com/feed/rss"},
    {"name": "MIT News", "url": "http://news.mit.edu/rss/news-rss.xml"},
]

for feed_data in feeds_to_add:
    feed, created = RSSFeed.objects.get_or_create(
        name=feed_data['name'],
        defaults={'url': feed_data['url']}
    )
    if created:
        print(f"Added: {feed.name}")
    else:
        print(f"Already exists: {feed.name}")

exit()
```

### 5. Fetch News from RSS Feeds

```bash
python manage.py fetch_feeds
```

This command will:
- Fetch the latest articles from all active RSS feeds
- Store them in the database
- Update the last_updated timestamp for each feed

### 6. Start the Development Server

```bash
python manage.py runserver
```

Visit `http://localhost:8000/` to see the homepage with tech news.

## Usage

### Homepage Features

- **View Latest News**: All articles sorted by publication date (newest first)
- **Filter by Source**: Use the dropdown to filter articles by specific news source
- **Pagination**: Navigate through articles (20 per page)
- **Read More**: Click "Read More" to go directly to the full article

### Management Commands

#### Fetch feeds
```bash
# Fetch from all active feeds
python manage.py fetch_feeds

# Fetch from specific feed (by ID)
python manage.py fetch_feeds --feed 1
```

#### Django Admin
- Access at `/admin/` after creating a superuser
- Manage RSS feeds, view articles, and configure feeds

## Database Models

### RSSFeed
- `name`: Name of the feed (e.g., "Hacker News")
- `url`: URL of the RSS feed
- `last_updated`: Timestamp of last fetch
- `is_active`: Enable/disable feed fetching
- `created_at`: When feed was added

### NewsItem
- `feed`: Foreign key to RSSFeed
- `title`: Article title
- `description`: Article description/summary
- `link`: URL to the full article
- `author`: Article author (if available)
- `published_date`: When article was published
- `source_name`: Name of the source feed
- `fetched_at`: When article was added to database

## Configuration

Edit `tech_news/settings.py` to customize:

```python
ITEMS_PER_PAGE = 20  # Articles per page
TIME_ZONE = 'UTC'     # Change timezone if needed
DEBUG = True          # Set to False for production
```

## Technologies

- **Django 4.2.11**: Web framework
- **feedparser 6.0.10**: RSS feed parsing
- **SQLite**: Database
- **HTML/CSS**: Frontend
- **Python 3.9+**: Programming language

## Future Enhancements

- Add cron job to automatically fetch feeds at regular intervals
- Search functionality for articles
- User preferences and saved articles
- Email notifications for breaking news
- API endpoints for mobile apps
- Dark mode support
- Advanced filtering (date range, keywords)

## Troubleshooting

### Database errors
If you get database errors, delete `db.sqlite3` and re-run migrations:
```bash
rm db.sqlite3
python manage.py migrate
```

### No articles showing
Make sure you have:
1. Added RSS feeds
2. Run `python manage.py fetch_feeds`
3. Feeds are set to `is_active = True`

### Feed parsing errors
Some feeds may have parsing issues. Check the logs when running fetch_feeds command for details.

## License

MIT License - Feel free to use and modify!

## Support

For issues or questions, create an issue in the repository or check the Django/feedparser documentation.
