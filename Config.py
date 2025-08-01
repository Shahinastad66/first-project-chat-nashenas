import os

BOT_TOKEN = os.eviron.get("BOT_TOKEN", "YOUR_BOT_TOKEN")
DatabaseName = "anonymouse_chat"
config = {
    "user"      : os.eviron.get("user", "root"),
    "password"  : os.eviron.get("password", "password"), 
    "host"      : os.eviron.get("host", "localhost"),
    "database"  : DatabaseName
}


