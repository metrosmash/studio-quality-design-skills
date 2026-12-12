#!/usr/bin/env python3
"""Generate an image through the ToAPIs image endpoint.

Reads the key from TOAPIS_API_KEY. Starts a generation, polls until it
completes, downloads the picture.

  python scripts\\toapis.py --prompt "..." --out slide-1-hook.png
  python scripts\\toapis.py --prompt "..." --out pose-1.png --ref sheet.png
"""

import argparse
import json
import mimetypes
import os
import sys
import time
import urllib.request
import uuid

BASE_URL = "https://toapis.com/v1"
BROWSER_UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"


def _request(req, timeout=60):
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8", "replace"))


def _auth_headers(api_key):
    return {"Authorization": f"Bearer {api_key}"}


def upload_image(path, api_key):
    with open(path, "rb") as f:
        blob = f.read()
    boundary = uuid.uuid4().hex
    filename = os.path.basename(path)
    ctype = mimetypes.guess_type(filename)[0] or "application/octet-stream"
    body = (
        f"--{boundary}\r\n"
        f'Content-Disposition: form-data; name="file"; filename="{filename}"\r\n'
        f"Content-Type: {ctype}\r\n\r\n"
    ).encode() + blob + f"\r\n--{boundary}--\r\n".encode()
    req = urllib.request.Request(
        f"{BASE_URL}/uploads/images",
        data=body,
        headers={**_auth_headers(api_key), "Content-Type": f"multipart/form-data; boundary={boundary}"},
        method="POST",
    )
    data = _request(req)
    inner = data.get("data", data)
    if isinstance(inner, dict):
        return inner.get("url") or data.get("url")
    if isinstance(inner, list) and inner:
        first = inner[0]
        return first.get("url") if isinstance(first, dict) else first
    raise RuntimeError(f"Unexpected upload response: {data}")


def start_generation(prompt, api_key, model, size, image_urls):
    payload = {"model": model, "prompt": prompt, "size": size, "n": 1, "metadata": {"resolution": "2K"}}
    if image_urls:
        payload["image_urls"] = image_urls
    req = urllib.request.Request(
        f"{BASE_URL}/images/generations",
        data=json.dumps(payload).encode(),
        headers={**_auth_headers(api_key), "Content-Type": "application/json"},
        method="POST",
    )
    data = _request(req)
    job_id = data.get("id")
    if not job_id and isinstance(data.get("data"), dict):
        job_id = data["data"].get("id")
    if not job_id:
        raise RuntimeError(f"No job id in response: {data}")
    return job_id


def poll_result(job_id, api_key, interval, timeout):
    deadline = time.time() + timeout
    while True:
        req = urllib.request.Request(
            f"{BASE_URL}/images/generations/{job_id}", headers=_auth_headers(api_key)
        )
        data = _request(req)
        status = data.get("status")
        if status == "completed":
            try:
                return data["result"]["data"][0]["url"]
            except (KeyError, IndexError, TypeError):
                raise RuntimeError(f"Completed but no image url: {data}")
        if status == "failed":
            raise RuntimeError(f"Generation failed: {data.get('error', data)}")
        if time.time() > deadline:
            raise TimeoutError(f"Timed out waiting for job {job_id}")
        time.sleep(interval)


def download(url, out_path):
    req = urllib.request.Request(url, headers={"User-Agent": BROWSER_UA})
    with urllib.request.urlopen(req, timeout=120) as resp, open(out_path, "wb") as f:
        f.write(resp.read())


def main():
    parser = argparse.ArgumentParser(description="Generate an image via ToAPIs.")
    parser.add_argument("--prompt", required=True, help="Image prompt, including the shared style block.")
    parser.add_argument("--out", required=True, help="Where to save the PNG.")
    parser.add_argument("--size", default="4:5", help="Aspect ratio, e.g. 4:5, 1:1, 9:16.")
    parser.add_argument("--model", default="gemini-3-pro-image-preview")
    parser.add_argument("--ref", action="append", default=[], help="Reference image to upload first. Repeatable.")
    parser.add_argument("--interval", type=int, default=5, help="Poll interval in seconds.")
    parser.add_argument("--timeout", type=int, default=300, help="Max seconds to wait.")
    parser.add_argument("--api-key", default=None, help="Defaults to TOAPIS_API_KEY.")
    args = parser.parse_args()

    api_key = args.api_key or os.environ.get("TOAPIS_API_KEY")
    if not api_key:
        print("Missing API key: set TOAPIS_API_KEY.", file=sys.stderr)
        return 1

    urls = [upload_image(p, api_key) for p in args.ref]
    job_id = start_generation(args.prompt, api_key, args.model, args.size, urls)
    print(f"Job started: {job_id}", flush=True)
    url = poll_result(job_id, api_key, args.interval, args.timeout)
    download(url, args.out)
    print(f"Saved: {args.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
