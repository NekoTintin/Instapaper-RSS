import os
import sqlite3

secret = """i_username="your_email_or_username"
i_password="your_password"

rss_link="your_rss_feed_link"
"""

# Create files and folders to run the project
def init():
	os.makedirs("data", exist_ok=True)

	# Initialize the database
	conn = sqlite3.connect("data/sent_articles.db")
	cur = conn.cursor()
	cur.execute("""
		CREATE TABLE IF NOT EXISTS articles (
				id INTEGER PRIMARY KEY AUTOINCREMENT,
				name TEXT NOT NULL,
				link TEXT UNIQUE NOT NULL,
				sent INTEGER DEFAULT 0)""")
	# Instapaper has cache, force id values to avoid cached articles
	#cur.execute("INSERT INTO articles (id, name, link, sent) VALUES (0, 'dummy', 'dummy', 0)")
	#cur.execute("DELETE FROM articles WHERE id = 0")
	conn.commit()
	conn.close()

	# Create a secret file and copy template
	if not os.path.exists("data/secret.py"):
		with open("data/secret.py", "w") as f:
			f.write(secret)

	print("Initialization complete. Please edit data/secret.py with your information.")

if __name__ == "__main__":
	init()
