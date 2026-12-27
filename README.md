# my-iptv

Self-updating IPTV playlist with only the channels you want. Filtered from [iptv-org](https://github.com/iptv-org/iptv) and ready for Jellyfin.

A GitHub Action runs every night and whenever `channels.txt` changes. It downloads the full iptv-org playlist and saves only your channels to `playlist.m3u`.

## Setup

1. Click **Use this template → Create a new repository**.
2. Pick your channels, either way works:
   - **In the browser:** use [my-iptv-web](https://albinkarlsson1999.github.io/my-iptv-web/) to search and save.
   - **By hand:** copy the `tvg-id` of each channel from the [full playlist](https://iptv-org.github.io/iptv/index.m3u) to `channels.txt`, one per line.

```
# Lines starting with # are ignored
SVT1.se@HD
SVT2.se@HD
```

The playlist updates within a minute or so, in the same order as `channels.txt`.

## Add it to Jellyfin

1. Go to **Dashboard → Live TV** and add an **M3U Tuner**.
2. Paste the URL to your playlist:
   ```
   https://raw.githubusercontent.com/YOUR-USERNAME/YOUR-REPO/main/playlist.m3u
   ```
3. Run **Refresh Guide** under **Scheduled Tasks**.

**Private repository?** The URL above only works for public ones. Clone the repo on your server with a read-only deploy key, run `git pull` on a schedule and use the path to `playlist.m3u` instead.

**No sound on some channels?** Edit the tuner and turn off **Ignore DTS**.

## Run locally

```bash
pip install python-dotenv
python filter.py
```

To change the source URL or timeout, copy `.env.example` to `.env` and edit it.

## Good to know

- This repo only contains links to streams listed by iptv-org. Some are geo-blocked or may stop working.
- GitHub pauses scheduled workflows in public repos after 60 days without activity. Turn them back on under **Actions**.
