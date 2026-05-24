#!/usr/bin/env python3
"""
Generate a Seedance 2.0 video via the Runware API.

Reads the API key from the RUNWARE_API_KEY environment variable.
Submits an async videoInference task, polls for the result, and downloads
the MP4 to D:/Seedance Outputs/ (or --output-dir).

Examples
--------
  # Text-to-video, 720p 16:9, 5 seconds, fast model
  python runware_generate.py "a cat astronaut floating outside the ISS, watching Earth" --model fast --resolution 720p --aspect 16:9 --duration 5

  # Image-to-video using a first-frame image
  python runware_generate.py "the scene comes alive, gentle camera push-in" --frame-first /path/to/first.jpg --duration 6

  # First and last frame
  python runware_generate.py "transition smoothly between the two states" --frame-first start.jpg --frame-last end.jpg --duration 8

  # Reference-images guided (up to 9)
  python runware_generate.py "blend these characters in a city street scene" --ref-image a.jpg --ref-image b.jpg

  # Video-to-video with audio reference
  python runware_generate.py "harbor pursuit at night" --ref-video clip.mp4 --ref-audio rain.mp3 --duration 5

Pricing (per second, includes audio)
------------------------------------
  seedance@2.0       480p $0.07  720p $0.16  1080p $0.40
  seedance@2.0-fast  480p $0.06  720p $0.13  (no 1080p)
"""

from __future__ import annotations

import argparse
import base64
import json
import mimetypes
import os
import re
import sys
import time
import uuid
from datetime import datetime
from pathlib import Path
from urllib.parse import urlparse

import urllib.request
import urllib.error

API_URL = "https://api.runware.ai/v1"
DEFAULT_OUTPUT_DIR = Path("D:/Seedance Outputs")
POLL_INTERVAL_SECONDS = 4
POLL_TIMEOUT_SECONDS = 900  # 15 minutes

MODEL_ALIASES = {
    "fast": "bytedance:seedance@2.0-fast",
    "full": "bytedance:seedance@2.0",
    "standard": "bytedance:seedance@2.0",
    "2.0": "bytedance:seedance@2.0",
    "2.0-fast": "bytedance:seedance@2.0-fast",
}

# Supported (resolution, aspect) -> (width, height) lookup.
DIMENSIONS = {
    ("480p", "16:9"): (864, 496),
    ("480p", "4:3"): (752, 560),
    ("480p", "1:1"): (640, 640),
    ("480p", "3:4"): (560, 752),
    ("480p", "9:16"): (496, 864),
    ("480p", "21:9"): (992, 432),
    ("720p", "16:9"): (1280, 720),
    ("720p", "4:3"): (1112, 834),
    ("720p", "1:1"): (960, 960),
    ("720p", "3:4"): (834, 1112),
    ("720p", "9:16"): (720, 1280),
    ("720p", "21:9"): (1470, 630),
    ("1080p", "16:9"): (1920, 1080),
    ("1080p", "4:3"): (1664, 1248),
    ("1080p", "1:1"): (1440, 1440),
    ("1080p", "3:4"): (1248, 1664),
    ("1080p", "9:16"): (1080, 1920),
    ("1080p", "21:9"): (2206, 946),
}


def die(msg: str, code: int = 1) -> None:
    print(f"error: {msg}", file=sys.stderr)
    sys.exit(code)


def to_image_input(value: str) -> str:
    """Pass URLs/UUIDs through; convert local file paths to data URIs."""
    if re.match(r"^https?://", value):
        return value
    if re.match(r"^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$", value, re.I):
        return value
    if value.startswith("data:"):
        return value
    path = Path(value)
    if not path.is_file():
        die(f"reference file not found: {value}")
    mime, _ = mimetypes.guess_type(str(path))
    if not mime:
        mime = "application/octet-stream"
    data = base64.b64encode(path.read_bytes()).decode("ascii")
    return f"data:{mime};base64,{data}"


def http_post(payload: list[dict], api_key: str) -> dict:
    body = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(
        API_URL,
        data=body,
        method="POST",
        headers={
            "Content-Type": "application/json",
            "Authorization": f"Bearer {api_key}",
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=60) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        detail = e.read().decode("utf-8", errors="replace")
        die(f"HTTP {e.code}: {detail}")
    except urllib.error.URLError as e:
        die(f"network error: {e.reason}")


def safe_filename_part(text: str, max_len: int = 60) -> str:
    cleaned = re.sub(r"[^A-Za-z0-9._-]+", "_", text.strip())
    cleaned = re.sub(r"_+", "_", cleaned).strip("_")
    return cleaned[:max_len] or "video"


def download(url: str, dest: Path) -> None:
    dest.parent.mkdir(parents=True, exist_ok=True)
    with urllib.request.urlopen(url, timeout=300) as resp, dest.open("wb") as out:
        chunk = resp.read(1024 * 64)
        while chunk:
            out.write(chunk)
            chunk = resp.read(1024 * 64)


def build_task(args: argparse.Namespace) -> dict:
    model = MODEL_ALIASES.get(args.model, args.model)

    task: dict = {
        "taskType": "videoInference",
        "taskUUID": str(uuid.uuid4()),
        "model": model,
        "positivePrompt": args.prompt,
        "deliveryMethod": "async",
        "outputType": "URL",
        "outputFormat": args.format,
        "outputQuality": args.quality,
        "includeCost": True,
        "numberResults": args.number,
        "settings": {"audio": not args.no_audio},
    }

    inputs: dict = {}
    if args.frame_first or args.frame_last:
        frames: list = []
        if args.frame_first:
            frames.append({"image": to_image_input(args.frame_first), "frame": "first"})
        if args.frame_last:
            frames.append({"image": to_image_input(args.frame_last), "frame": "last"})
        inputs["frameImages"] = frames
    else:
        if args.ref_image:
            inputs["referenceImages"] = [to_image_input(v) for v in args.ref_image]
        if args.ref_video:
            inputs["referenceVideos"] = [to_image_input(v) for v in args.ref_video]
        if args.ref_audio:
            inputs["referenceAudios"] = [to_image_input(v) for v in args.ref_audio]

    if inputs:
        task["inputs"] = inputs

    if not inputs.get("frameImages"):
        # Need width/height (or resolution) when not using frameImages.
        if args.width and args.height:
            task["width"] = args.width
            task["height"] = args.height
        else:
            dim = DIMENSIONS.get((args.resolution, args.aspect))
            if dim is None:
                die(
                    f"unsupported (resolution, aspect) combo: ({args.resolution}, {args.aspect}). "
                    f"See DIMENSIONS table in the script for valid pairs."
                )
            if args.resolution == "1080p" and model.endswith("-fast"):
                die("seedance@2.0-fast does not support 1080p — pick 480p or 720p, or use --model full")
            task["width"], task["height"] = dim

    if args.duration:
        # API requires integer 4-15 even though docs say "float".
        dur_int = int(round(args.duration))
        if dur_int < 4 or dur_int > 15:
            die(f"duration must be between 4 and 15 seconds (got {args.duration})")
        task["duration"] = dur_int

    if args.seed is not None:
        task["seed"] = args.seed

    return task


def poll_for_result(task_uuid: str, api_key: str) -> dict:
    deadline = time.time() + POLL_TIMEOUT_SECONDS
    poll_task = [{"taskType": "getResponse", "taskUUID": task_uuid}]
    print(f"polling for task {task_uuid} ...", flush=True)
    while time.time() < deadline:
        resp = http_post(poll_task, api_key)
        data_items = resp.get("data", []) or []
        for item in data_items:
            if item.get("taskUUID") == task_uuid and item.get("videoURL"):
                return item
        errors = resp.get("errors") or []
        if errors:
            err = errors[0]
            if err.get("code") in {"taskNotFound", "taskInProgress", "taskQueued"}:
                pass  # keep polling
            else:
                die(f"task error: {json.dumps(err)}")
        print(".", end="", flush=True)
        time.sleep(POLL_INTERVAL_SECONDS)
    die(f"timed out after {POLL_TIMEOUT_SECONDS}s waiting for task {task_uuid}")


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(
        description="Generate a Seedance 2.0 video via the Runware API.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    p.add_argument("prompt", help="Positive prompt (2-3000 chars). Quote it.")
    p.add_argument("--model", default="fast", help="fast | full (default: fast)")
    p.add_argument("--resolution", default="720p", choices=["480p", "720p", "1080p"])
    p.add_argument("--aspect", default="16:9",
                   choices=["16:9", "9:16", "4:3", "3:4", "1:1", "21:9"])
    p.add_argument("--width", type=int, help="Override width (must pair with --height)")
    p.add_argument("--height", type=int, help="Override height (must pair with --width)")
    p.add_argument("--duration", type=float, help="Seconds (e.g. 5). Omit for auto.")
    p.add_argument("--seed", type=int, help="Fixed seed for reproducibility.")
    p.add_argument("--number", type=int, default=1, choices=[1, 2, 3, 4],
                   help="Number of variations (default: 1)")
    p.add_argument("--no-audio", action="store_true",
                   help="Disable synchronized audio (default: audio on).")
    p.add_argument("--format", default="MP4", choices=["MP4", "WEBM", "MOV"])
    p.add_argument("--quality", type=int, default=95, help="20-99 (default: 95)")
    p.add_argument("--frame-first", help="Image URL/path/UUID for the first frame.")
    p.add_argument("--frame-last", help="Image URL/path/UUID for the last frame.")
    p.add_argument("--ref-image", action="append", default=[],
                   help="Reference image (URL/path/UUID). Repeatable (up to 9).")
    p.add_argument("--ref-video", action="append", default=[],
                   help="Reference video (URL/UUID). Repeatable (up to 3).")
    p.add_argument("--ref-audio", action="append", default=[],
                   help="Reference audio (URL/UUID). Repeatable (up to 3).")
    p.add_argument("--output-dir", default=str(DEFAULT_OUTPUT_DIR),
                   help=f"Where to save the MP4 (default: {DEFAULT_OUTPUT_DIR})")
    p.add_argument("--name", help="Filename stem. Default: timestamp + first words of prompt.")
    p.add_argument("--dry-run", action="store_true",
                   help="Print the request body and exit without submitting.")
    return p.parse_args()


def main() -> None:
    args = parse_args()

    api_key = os.environ.get("RUNWARE_API_KEY", "").strip()
    if not api_key and not args.dry_run:
        die("RUNWARE_API_KEY is not set in the environment.")

    task = build_task(args)

    if args.dry_run:
        print(json.dumps([task], indent=2))
        return

    print(f"submitting task -> {task['model']}  {task.get('width')}x{task.get('height')}  "
          f"duration={task.get('duration', 'auto')}  audio={task['settings']['audio']}", flush=True)
    submit = http_post([task], api_key)

    # Find the actual task acknowledgment.
    data_items = submit.get("data", []) or []
    errors = submit.get("errors") or []
    if errors and not data_items:
        die(f"submission failed: {json.dumps(errors[0])}")

    # Some tasks return immediately, some are async. Handle both.
    item = next((d for d in data_items if d.get("taskUUID") == task["taskUUID"]), None)
    if item and item.get("videoURL"):
        result = item
    else:
        result = poll_for_result(task["taskUUID"], api_key)

    video_url = result["videoURL"]
    cost = result.get("cost")
    seed = result.get("seed")
    print(f"\ntask complete. videoURL={video_url}", flush=True)
    if cost is not None:
        print(f"cost: ${cost:.4f}", flush=True)
    if seed is not None:
        print(f"seed: {seed}", flush=True)

    timestamp = datetime.now().strftime("%Y%m%d-%H%M%S")
    stem = args.name or f"{timestamp}_{safe_filename_part(args.prompt)}"
    ext = ".mp4" if args.format == "MP4" else ".webm" if args.format == "WEBM" else ".mov"
    dest = Path(args.output_dir) / f"{stem}{ext}"

    print(f"downloading -> {dest} ...", flush=True)
    download(video_url, dest)

    sidecar = dest.with_suffix(dest.suffix + ".json")
    sidecar.write_text(json.dumps({
        "model": task["model"],
        "prompt": args.prompt,
        "width": task.get("width"),
        "height": task.get("height"),
        "duration": task.get("duration"),
        "audio": task["settings"]["audio"],
        "seed": seed,
        "cost": cost,
        "videoURL": video_url,
        "videoUUID": result.get("videoUUID"),
        "taskUUID": task["taskUUID"],
        "timestamp": timestamp,
    }, indent=2, ensure_ascii=False), encoding="utf-8")

    print(f"done: {dest}", flush=True)


if __name__ == "__main__":
    main()
