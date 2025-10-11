# Instapaper-RSS
Auto upload articles from any RSS source to Instapaper.

## Usage
- Run startup.py to create ```secret.py``` and ```sent_articles.db```.
- Open secret.py, it will look like this:
```python
i_username="your_email_or_username"
i_password="your_password"

rss_link="your_rss_feed_link"
```
- Replace placeholder values with your own.
# Schedule
It depends on your system.
## 🐧Linux
Good old Cron saves the day !
```bash
crontab -e
```
Example:
```bash
0 * * * * /usr/bin/python3 /path/to/main.py >> /path/to/logs.txt 2>&1 # Every hours
```
[Crontab Guru](https://crontab.guru/) is your friend !\
Don't forget to use absolute paths !

## 🪟 Windows
Create a Task in Task Scheduler:
```
Program/script: python
Add arguments: "C:\path\to\main.py"
Start in: "C:\path\to\your\folder"
```
Set your desired interval in the **Triggers** tab.

## 🍎 Mac OS
With ```launchd```, create a ```.plist``` file in ```~/Library/LaunchAgents/```\
Example file (runs every hour):
```xml
<plist version="1.0">
  <dict>
    <key>Label</key><string>com.instapaper.rss</string>
    <key>ProgramArguments</key>
    <array>
      <string>/usr/bin/python3</string>
      <string>/path/to/main.py</string>
    </array>
    <key>StartInterval</key><integer>3600</integer>
    <key>RunAtLoad</key><true/>
  </dict>
</plist>
```
And load it:
```bash
launchctl load ~/Library/LaunchAgents/com.instapaper.rss.plist
```