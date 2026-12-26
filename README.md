# my-iptv

Self-updating IPTV playlist with only the channels you want. Filtered from [iptv-org](https://github.com/iptv-org/iptv) and ready for Jellyfin

A GitHub Action runs every night and whenever `channels.txt` changes. It downloads the full iptv-org playlist and saves only your channels to `playlist.m3u`.

Prefer a web interface? Try [my-iptv-web](https://github.com/albinkarlsson1999/my-iptv-web) to search for channels and save them to your playlist.

## Setup

1. Fork this repo and enable workflows under the **Actions** tab.
2. Find your channels in the [full playlist](https://iptv-org.github.io/iptv/index.m3u) and copy their `tvg-id`.
3. Add them to `channels.txt`, one per line:
   ```
   # Lines starting with # are ignored
   SVT1.se@HD
   SVT2.se@HD
   ```
4. Commit the change. The playlist updates automatically, in the same order as `channels.txt`.

## Add it to Jellyfin

1. Go to **Dashboard → Live TV** and add an **M3U Tuner**.
2. Paste the URL to your own playlist:
   ```
   https://raw.githubusercontent.com/YOUR-USERNAME/my-iptv/main/playlist.m3u
   ```
3. Run **Refresh Guide** under **Scheduled Tasks**.


## Run locally

```bash
pip install python-dotenv
python filter.py
```

To change the source URL or timeout, copy `.env.example` to `.env` and edit it.

## Note

This repo only contains links to streams listed by iptv-org. Some channels are geo-blocked or may stop working.