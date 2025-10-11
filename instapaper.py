import startup
import feedparser
import sqlite3
import requests
import json

try:
	import data.secret as secret
except ModuleNotFoundError:
	print("The folder data is missing. Please launch startup.py to create needed files.")
	exit(1)

def add_to_instapaper(name: str, link: str) -> bool:
	api_url = "https://www.instapaper.com/api/add"
	data = {"url": link, "title": name}
	resp = requests.post(api_url, data=data, auth=(secret.i_username, secret.i_password))
	return resp.status_code == 201

def get_rss() -> feedparser.FeedParserDict:
	link = secret.rss_link
	feed = feedparser.parse(link)
	if (feed.bozo):
		print("Error with RSS parsing:", feed.bozo_exception)
		return None
	return feed

def add_links(feed: feedparser.FeedParserDict):
	conn = sqlite3.connect("./data/sent_articles.db")
	cur = conn.cursor()
	for entry in feed.entries:
		try:
			cur.execute("INSERT INTO articles (name, link, sent) VALUES (?, ?, ?)", (entry.title, entry.link, False))
		except sqlite3.IntegrityError:
			# Link already exists
			print(f"Link already in DB, skipped: {entry.title}")
	conn.commit()
	conn.close()

def scrap_unread_articles():
	try:
		conn = sqlite3.connect("./data/sent_articles.db")
	except:
		print("Error when connecting to DB")
		return
	cur = conn.cursor()
	cur.execute("SELECT id, name, link FROM articles WHERE sent = 0")
	articles = cur.fetchall()

	# Scrap article content
	for article in articles:
		resp = requests.get(article[2])
		if (add_to_instapaper(article[1], article[2], resp.text) == True):
			cur.execute("UPDATE articles SET sent = 1 WHERE id = ?", (article[0],))
			conn.commit()
			print(f"Article '{article[1]}' added to Instapaper.")
		else:
			print(f"Failed to add article '{article[1]}' to Instapaper.")
			print("Article will be skipped for now, will retry next time.")
	conn.close()

def main():
	# Fetch the RSS feed
	feed = get_rss()
	if feed is None:
		return
	# Add all links to the db
	add_links(feed)
	# Scrap unread articles and add them to Instapaper
	scrap_unread_articles()

if __name__ == "__main__":
	main()