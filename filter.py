from urllib.request import urlopen
import os
from dotenv import load_dotenv

load_dotenv()
url = os.getenv("PLAYLIST_URL")
urlTimeout = int(os.getenv("PLAYLIST_TIMEOUT", "30"))

# Read the channel ids that we want from channels.txt
wanted = []
with open("channels.txt", encoding="utf-8") as f:
    for line in f:
        channel = line.strip()
        if channel != "":
            wanted.append(channel)



# Grab the ID from the line
def get_id(line):
    if "tvg-id=\"" not in line:
        return None

    after = line.split("tvg-id=\"")[1]
    return after.split("\"")[0]

with urlopen(url, timeout=urlTimeout) as response:
    text = response.read().decode("utf-8")
