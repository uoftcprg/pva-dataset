from sys import argv
import csv
import os

from moviepy import VideoFileClip
from tqdm import tqdm, trange

VIDEO_DIRPATH = argv[1]
SCREENSHOT_INTERVAL = int(argv[2])
SCREENSHOT_DIRPATH = argv[3]
SCREENSHOT_METADATA_PATH = argv[4]
VIDEO_EXTENSIONS = '.mp4', '.mov', '.avi', '.mkv'
SCREENSHOT_EXTENSION = '.png'


def main():
    os.makedirs(SCREENSHOT_DIRPATH, exist_ok=True)

    with open(SCREENSHOT_METADATA_PATH, 'w') as file:
        writer = csv.writer(file)

        writer.writerow(['video_path', 'screenshot_path'])

        for filename in tqdm(os.listdir(VIDEO_DIRPATH)):
            if filename.lower().endswith(VIDEO_EXTENSIONS):
                video_path = os.path.join(VIDEO_DIRPATH, filename)
                clip = VideoFileClip(video_path)
                duration = int(clip.duration)

                for t in trange(0, duration, SCREENSHOT_INTERVAL, leave=False):
                    screenshot_filename = (
                        f'{os.path.splitext(filename)[0]}_{t:04d}'
                        f'.{SCREENSHOT_EXTENSION}'
                    )
                    screenshot_path = os.path.join(
                        SCREENSHOT_DIRPATH,
                        screenshot_filename,
                    )

                    clip.save_frame(screenshot_path, t)
                    writer.writerow([video_path, screenshot_path])

                clip.close()


if __name__ == '__main__':
    main()
