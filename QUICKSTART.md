# Quick Start Guide - Tech News Website

## Option 1: Automated Setup (Recommended)

### On Windows:
```bash
setup.bat
```

### On Mac/Linux:
```bash
bash setup.sh
```

This will:
- Install all dependencies
- Set up the database
- Add 8 tech news RSS feeds
- Fetch ~200 latest articles
- Display instructions to start the server

---

## Option 2: Manual Setup

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Create Database
```bash
python manage.py migrate
python manage.py makemigrations news
python manage.py migrate news
```

### 3. Add RSS Feeds
```bash
python manage.py shell < populate_feeds.py
```

### 4. Fetch Articles
```bash
python manage.py fetch_feeds
```

### 5. Start the Server
```bash
python manage.py runserver
```

### 6. Visit the Website
Open your browser and go to: **http://localhost:8000**

---

## Features to Try

### Homepage
- View all latest tech news articles
- Sorted by publication date (newest first)
- Beautiful card-based layout
- 20 articles per page with pagination

### Filtering
- Click the dropdown to filter articles by source
- Sources include: Hacker News, TechCrunch, The Verge, and more

### Reading Articles
- Click "Read More" on any article to visit the original source
- All articles open in a new tab

---

## Admin Panel

Create a super user to access the admin panel:

```bash
python manage.py createsuperuser
```

Then visit: **http://localhost:8000/admin/**

### Admin Features:
- View and manage all RSS feeds
- View all articles in the database
- Enable/disable feeds
- See statistics about fetching

---

## Update Articles

To fetch fresh articles:

```bash
python manage.py fetch_feeds
```

This command:
- Fetches the latest articles from all active feeds
- Skips duplicates
- Updates the database with new content

---

## Project Structure

```
tech-news-website/
├── manage.py                 # Django management
├── requirements.txt          # Python dependencies
├── setup.bat & setup.sh      # Automated setup scripts
├── tech_news/                # Project settings
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── news/                     # News app
│   ├── models.py            # RSSFeed, NewsItem
│   ├── views.py             # Homepage view
│   ├── admin.py             # Admin interface
│   └── management/commands/fetch_feeds.py
├── templates/
│   ├── base.html            # Base template
│   └── news/homepage.html   # Homepage
└── db.sqlite3               # Database (created after migration)
```

---

## Troubleshooting

### "No module named Django"
```bash
pip install -r requirements.txt
```

### "no such table: news_rssfeed"
```bash
python manage.py makemigrations
python manage.py migrate
```

### No articles showing
1. Make sure feeds are added: `python manage.py shell < populate_feeds.py`
2. Fetch articles: `python manage.py fetch_feeds`
3. Check database: `python manage.py dbshell`

### Port 8000 already in use
```bash
python manage.py runserver 8001
```

Then visit: **http://localhost:8001**

---

## Customization

### Add More RSS Feeds

Edit `populate_feeds.py` and add more feeds to the `TECH_RSS_FEEDS` list:

```python
{
    "name": "Your Feed Name",
    "url": "https://example.com/rss"
},
```

Then run:
```bash
python manage.py shell < populate_feeds.py
python manage.py fetch_feeds
```

### Change Articles Per Page

Edit `tech_news/settings.py`:
```python
ITEMS_PER_PAGE = 30  # Instead of 20
```

### Customize Styling

Edit `templates/base.html` to change colors, fonts, and layout.

---

## Performance Tips

### Automatic Feed Updates (Cron)

To automatically fetch feeds periodically, set up a cron job:

```bash
# Update feeds every 2 hours
0 */2 * * * cd /path/to/project && python manage.py fetch_feeds
```

### Database Optimization

For larger databases, create indexes:
```bash
python manage.py dbshell
CREATE INDEX idx_published ON news_newsitem(published_date DESC);
CREATE INDEX idx_source ON news_newsitem(source_name);
```

---

## Next Steps

- [ ] Try the homepage at http://localhost:8000
- [ ] Filter articles by source
- [ ] Create a super user for the admin panel
- [ ] Add more RSS feeds
- [ ] Set up automatic feed updates

---

## Support & Resources

- **Django Docs**: https://docs.djangoproject.com/
- **feedparser Docs**: https://feedparser.readthedocs.io/
- **SQLite Docs**: https://www.sqlite.org/

Enjoy your Tech News Website!
