# Poker Video Annotations

A collection of poker video annotations.

## Instructions

Download the videos.

```console
yt-dlp -a data/urls.txt -o 'data/videos/%(title)s.%(ext)s' -u [username] -p [password]
```

Take screenshots.

```console
python screenshots.py data/videos/ 10 data/screenshots/ data/screenshots/metadata.csv
```
