# Poker Video Annotations

A collection of poker video annotations: hand histories, in the [PHH format](https://github.com/uoftcprg/phh-std), extracted from WSOP broadcasts.

## Instructions

Download the videos.

```console
yt-dlp -a data/urls.txt -o 'data/videos/%(title)s%(ext)s' -u [username] -p [password]
```

Put an Anthropic API key in `.env` as `ANTHROPIC_API_KEY=...` and install the requirements.

```console
pip install -r requirements.txt
```

Save a frame every 2 seconds (decoded on an NVIDIA GPU).

```console
python frames.py data/videos/*.mp4
```

Transcribe the TV graphics in each frame with Claude Haiku.

```console
python read.py data/frames/*
```

Reconstruct the hands with Claude Opus and validate them with PokerKit.

```console
python hands.py data/reads/*
```
