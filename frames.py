"""Save one frame every 2 seconds of each video (frame k is at 2 * (k - 1) s).

Usage: python frames.py data/videos/*.mp4
"""

from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from sys import argv
import subprocess

INTERVAL = 2


def extract(video):
    frames = Path('data/frames') / video.stem
    temp = frames.with_name(frames.name + '.temp')

    if frames.exists():
        return

    temp.mkdir(parents=True, exist_ok=True)
    subprocess.run(
        [
            'ffmpeg', '-v', 'error', '-y', '-skip_frame', 'noref',
            '-hwaccel', 'cuda', '-hwaccel_output_format', 'cuda', '-i', video,
            '-vf', f'fps=1/{INTERVAL},hwdownload,format=nv12',
            '-q:v', '3', temp / '%05d.jpg',
        ],
        check=True,
    )
    temp.rename(frames)
    print(frames)


with ThreadPoolExecutor(3) as executor:
    list(executor.map(extract, map(Path, argv[1:])))
