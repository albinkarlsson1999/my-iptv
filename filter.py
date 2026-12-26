import urllib
from urllib.request import urlopen

url = "https://iptv-org.github.io/iptv/index.m3u"

wanted = []

def get_id(line):
    if "tvg-id=\"" not in line:
        return None

    after = line.split("tvg-id=\"")[1]
    return after.split("\"")[0]

with open("channels.txt", encoding="utf-8") as f:
    for line in f:
        channel = line.strip()
        if channel != "":
            wanted.append(channel)

print(wanted)