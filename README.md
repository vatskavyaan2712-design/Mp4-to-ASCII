# mp4-to-ascii-cli

Play any MP4 video directly inside your terminal as flicker-free ASCII art in ~80 lines of Python.

![ASCII Video Demo](demo.gif)

## Why It Runs Smoothly
- **Vectorized pixel mapping:** Uses NumPy indexing across `" .:-=+*#%@"` instead of slow nested Python loops.
- **No screen flicker:** Moves the cursor back to the top-left with `\033[H` between frames instead of calling `clear` / `cls` repeatedly.
- **True proportions:** Scales frame height by `0.55` to compensate for tall terminal character cells.

## Quickstart

```bash
git clone https://github.com
cd mp4-to-ascii-cli
pip install -r requirements.txt
python ascii_player.py path/to/video.mp4
```

## Options

| Flag | Default | Description |
| :--- | :--- | :--- |
| `-w`, `--width` | `100` | Output width in characters |
| `--fps` | Video FPS (fallback `30`) | Override playback frame rate |

Example with a wider terminal:

```bash
python ascii_player.py sample.mp4 --width 140 --fps 24
```

Press `Ctrl+C` at any time to stop playback cleanly.

## License

MIT
