import argparse
import os
import sys
import time
import cv2
import numpy as np

# ASCII characters ordered from darkest to brightest
ASCII_CHARS = np.asarray(list(" .:-=+*#%@"))


def frame_to_ascii(frame, width=100):
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    # 0.55 accounts for tall terminal character cells
    orig_h, orig_w = gray.shape
    aspect_ratio = orig_h / orig_w
    new_height = max(1, int(width * aspect_ratio * 0.55))

    resized = cv2.resize(gray, (width, new_height))

    # Map pixel brightness (0-255) to ASCII character indices
    indices = (resized / 256 * len(ASCII_CHARS)).astype(int)
    ascii_matrix = ASCII_CHARS[indices]

    return "\n".join("".join(row) for row in ascii_matrix)


def play_ascii_video(video_path, width=100, fps_override=None):
    if not os.path.isfile(video_path):
        print(f"Error: File not found: {video_path}", file=sys.stderr)
        sys.exit(1)

    cap = cv2.VideoCapture(video_path)
    if not cap.isOpened():
        print(f"Error: Could not open video file: {video_path}", file=sys.stderr)
        sys.exit(1)

    fps = fps_override or cap.get(cv2.CAP_PROP_FPS) or 30
    frame_delay = 1.0 / fps

    # Enable ANSI escape handling on Windows terminals
    if os.name == "nt":
        os.system("")
    os.system("cls" if os.name == "nt" else "clear")

    try:
        while True:
            start_time = time.time()
            ret, frame = cap.read()
            if not ret:
                break

            ascii_frame = frame_to_ascii(frame, width)

            # Reset cursor to top-left instead of clearing to avoid flicker
            print(f"\033[H{ascii_frame}", end="", flush=True)

            elapsed = time.time() - start_time
            time.sleep(max(0.0, frame_delay - elapsed))
    except KeyboardInterrupt:
        pass
    finally:
        cap.release()
        print("\nPlayback finished.")


def main():
    parser = argparse.ArgumentParser(
        description="Play MP4 videos as ASCII art right in your terminal."
    )
    parser.add_argument("video", help="Path to the input video file (e.g., clip.mp4)")
    parser.add_argument(
        "-w", "--width", type=int, default=100, help="Output width in characters (default: 100)"
    )
    parser.add_argument(
        "--fps", type=float, default=None, help="Override playback frame rate"
    )
    args = parser.parse_args()

    play_ascii_video(args.video, width=args.width, fps_override=args.fps)


if __name__ == "__main__":
    main()
