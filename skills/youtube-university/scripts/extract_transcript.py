#!/usr/bin/env python3
"""
YouTube transcript fetcher for the YouTube University skill.

READ-ONLY. This script never installs anything and never changes your files.
It reads from YouTube and prints the result to the screen. If it falls back
to yt-dlp, the caption file goes into a temporary folder that is deleted
before the script exits. That makes it safe to run in Claude Code plan mode.

Usage:
    python3 extract_transcript.py <YOUTUBE_URL_OR_VIDEO_ID> [--format json|text]
                                  [--method auto|api|ytdlp] [--retry-wait SECONDS]

What it tries (method "auto", the default):
    1. youtube-transcript-api: fast, a few light requests.
    2. If YouTube pushes back (rate limit), wait once and retry once.
    3. yt-dlp captions, if yt-dlp is installed.
It never loops. Repeated requests are what get an internet connection
rate-limited by YouTube in the first place.

Output:
    JSON (default) with "ok": true and the transcript, or "ok": false with
    "error_type", "error" and "next_step". "--format text" prints a compact,
    timestamped transcript instead, which is easier to read for long videos.

Exit codes: 0 = transcript printed, 1 = no transcript (output says why),
2 = the input was not a YouTube link or video ID.

Works with Python 3.8+ (including the macOS system Python 3.9) and with both
the old (0.6.x) and new (1.x) versions of youtube-transcript-api.
"""

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
import warnings
from urllib.parse import parse_qs, quote, urlparse
from urllib.request import Request, urlopen

# The macOS system Python is built against LibreSSL, so urllib3 prints a
# "NotOpenSSLWarning" on every run. It is harmless noise; hide it so the
# output stays clean JSON.
warnings.filterwarnings("ignore")

ID_RE = re.compile(r"^[A-Za-z0-9_-]{11}$")
ENGLISH = ["en", "en-US", "en-GB"]
USER_AGENT = (
    "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/128.0 Safari/537.36"
)

NEXT_STEPS = {
    "BLOCKED": (
        "YouTube is rate-limiting this internet connection right now (HTTP 429 or "
        "Google's 'unusual traffic' page). It clears on its own, usually within "
        "minutes to a few hours. Do not retry in a loop: every extra request makes "
        "the block last longer. Wait at least 10 minutes and run this script once "
        "more. If it is still blocked, ask the user to paste the transcript "
        "(on a computer: open the video, click '...more' under the title, click "
        "'Show transcript', select all, copy, paste it into the chat). Do not build the analysis from the title, chapters or "
        "description without telling them first."
    ),
    "NETWORK": (
        "This computer could not reach YouTube at all (offline, a firewall, or a "
        "cloud sandbox that does not allow youtube.com). Run the skill from Claude "
        "Code on the user's own computer instead, or ask them to paste the transcript "
        "(on a computer: open the video, click '...more' under the title, click "
        "'Show transcript', select all, copy, paste it into the chat). Never build "
        "the analysis from the title or description alone."
    ),
    "MISSING_PACKAGE": (
        "The youtube-transcript-api package is not installed and yt-dlp is not "
        "available either. Tell the user what you want to install and why, get "
        "their yes, then install the package once and rerun this script. "
        "Mac (Claude Code): python3 -m pip install --user -U youtube-transcript-api . "
        "Cowork or Linux: pip install --break-system-packages youtube-transcript-api . "
        "If that fails with 'No space left on device': pip install --target "
        "<a folder you own> youtube-transcript-api, then rerun with PYTHONPATH set "
        "to that folder. Never install anything without the user's yes."
    ),
    "NO_CAPTIONS": (
        "This video has no captions YouTube will share. Ask the user to paste the key "
        "parts, or offer to transcribe the audio with a tool the user already has "
        "(get their OK first: it may download files or cost money)."
    ),
    "AGE_RESTRICTED": (
        "The video is age-restricted, so YouTube wants a signed-in viewer. Ask "
        "the user to paste the transcript from the video's transcript panel while "
        "signed in."
    ),
    "VIDEO_UNAVAILABLE": (
        "YouTube says this video is private, removed, restricted to paying subscribers or blocked in "
        "this region. Double-check the link with the user."
    ),
    "UNKNOWN": (
        "Something unexpected went wrong (see 'attempts'). Run the script once more. "
        "If it fails again, show the user the error instead of guessing what the "
        "video says."
    ),
}

MESSAGES = {
    "BLOCKED": "YouTube is rate-limiting this connection, so the transcript could not be fetched.",
    "NETWORK": "Could not connect to YouTube from this computer.",
    "MISSING_PACKAGE": "youtube-transcript-api is not installed (and yt-dlp was not found).",
    "NO_CAPTIONS": "This video has no captions available.",
    "AGE_RESTRICTED": "This video is age-restricted.",
    "VIDEO_UNAVAILABLE": "YouTube reports this video as unavailable.",
    "UNKNOWN": "Could not fetch the transcript for an unexpected reason.",
}


class FetchError(Exception):
    """A classified failure from one fetch method."""

    def __init__(self, error_type, detail):
        Exception.__init__(self, detail)
        self.error_type = error_type
        self.detail = detail


# ---------------------------------------------------------------- input


def extract_video_id(raw):
    """Pull the 11-character video ID out of any common YouTube link."""
    s = raw.strip().strip("<>\"'")
    if ID_RE.match(s):
        return s
    if "://" not in s:
        s = "https://" + s
    p = urlparse(s)
    host = (p.hostname or "").lower()
    for prefix in ("www.", "m.", "music."):
        if host.startswith(prefix):
            host = host[len(prefix):]
    parts = [x for x in p.path.split("/") if x]
    candidate = None
    if host in ("youtube.com", "youtube-nocookie.com"):
        if parts[:1] == ["watch"]:
            candidate = (parse_qs(p.query).get("v") or [None])[0]
        elif len(parts) >= 2 and parts[0] in ("embed", "shorts", "v", "live", "e"):
            candidate = parts[1]
    elif host == "youtu.be" and parts:
        candidate = parts[0]
    if candidate and ID_RE.match(candidate):
        return candidate
    raise ValueError("Could not find a YouTube video ID in: %s" % raw)


# ---------------------------------------------------------------- helpers


def clean_text(text):
    return re.sub(r"\s+", " ", (text or "").replace("\n", " ")).strip()


def hms(seconds):
    seconds = int(seconds or 0)
    h, rem = divmod(seconds, 3600)
    m, s = divmod(rem, 60)
    return "%d:%02d:%02d" % (h, m, s) if h else "%d:%02d" % (m, s)


def fetch_metadata(video_id, timeout=10):
    """Title and channel from YouTube's public oEmbed endpoint. Best effort."""
    target = "https://www.youtube.com/watch?v=" + video_id
    url = "https://www.youtube.com/oembed?format=json&url=" + quote(target, safe="")
    try:
        req = Request(url, headers={"User-Agent": USER_AGENT})
        with urlopen(req, timeout=timeout) as resp:
            data = json.loads(resp.read().decode("utf-8", "replace"))
        return {"title": data.get("title"), "channel": data.get("author_name")}
    except Exception:
        return {}


def classify(exc_name, text, video_id=""):
    """Map an exception name plus its message to one of our error types."""
    t = (text or "").replace(video_id, "") if video_id else (text or "")
    low = t.lower()
    if exc_name in ("RequestBlocked", "IpBlocked", "TooManyRequests"):
        return "BLOCKED"
    if (
        re.search(r"\b429\b", t)
        or "too many requests" in low
        or "blocking requests from your ip" in low
        or "unusual traffic" in low
        or "not a bot" in low
        or "<title>sorry" in low
    ):
        return "BLOCKED"
    if exc_name in ("TranscriptsDisabled", "NoTranscriptFound", "NoTranscriptAvailable"):
        return "NO_CAPTIONS"
    if exc_name == "AgeRestricted" or "confirm your age" in low or "age-restricted" in low:
        return "AGE_RESTRICTED"
    if exc_name in ("VideoUnavailable", "VideoUnplayable", "InvalidVideoId") or any(
        k in low for k in (
            "private video", "video unavailable", "has been removed",
            "join this channel", "not available in your country",
        )
    ):
        return "VIDEO_UNAVAILABLE"
    if exc_name in (
        "ConnectionError", "ProxyError", "SSLError", "Timeout", "ReadTimeout",
        "ConnectTimeout", "URLError", "gaierror", "timeout",
    ) or any(
        k in low for k in (
            "max retries exceeded", "name or service not known",
            "nodename nor servname", "temporary failure in name resolution",
            "tunnel connection failed", "connection refused", "network is unreachable",
        )
    ):
        return "NETWORK"
    return "UNKNOWN"


def build_segments(rows):
    """rows: iterable of (start, duration, text). Drops empties and exact repeats."""
    segments = []
    last = None
    for start, duration, text in rows:
        text = clean_text(text)
        if not text or text == last:
            continue
        segments.append({
            "start": round(float(start or 0), 2),
            "duration": round(float(duration or 0), 2),
            "text": text,
        })
        last = text
    return segments


# ---------------------------------------------------------------- method 1


def fetch_with_api(video_id):
    """youtube-transcript-api. Prefers English, otherwise any language."""
    try:
        from youtube_transcript_api import YouTubeTranscriptApi
    except ImportError:
        raise FetchError("MISSING_PACKAGE", "youtube-transcript-api is not installed")
    except Exception as exc:
        # Installed, but it (or a library it needs) does not work with this
        # Python version. Reinstalling with this Python's pip fixes it.
        raise FetchError(
            "MISSING_PACKAGE",
            "youtube-transcript-api is installed but failed to load on Python %s (%s: %s). "
            "Reinstall it with this Python: %s -m pip install --user -U --force-reinstall "
            "youtube-transcript-api" % (
                sys.version.split()[0], type(exc).__name__, clean_text(str(exc))[:200],
                os.path.basename(sys.executable) or "python3"),
        )

    try:
        api = YouTubeTranscriptApi()
        if hasattr(api, "list"):  # version 1.x
            transcript_list = api.list(video_id)
        else:  # version 0.6.x
            transcript_list = YouTubeTranscriptApi.list_transcripts(video_id)

        transcript = None
        try:
            transcript = transcript_list.find_transcript(ENGLISH)
        except Exception as exc:
            if type(exc).__name__ != "NoTranscriptFound":
                raise
        if transcript is None:
            available = list(transcript_list)
            if not available:
                raise FetchError("NO_CAPTIONS", "no transcripts listed for this video")
            manual = [t for t in available if not getattr(t, "is_generated", False)]
            transcript = (manual or available)[0]

        fetched = transcript.fetch()
        rows = []
        for item in fetched:
            if isinstance(item, dict):  # version 0.6.x returns dicts
                rows.append((item.get("start", 0), item.get("duration", 0), item.get("text", "")))
            else:
                rows.append((item.start, item.duration, item.text))
    except FetchError:
        raise
    except Exception as exc:
        name = type(exc).__name__
        detail = ("%s: %s" % (name, clean_text(str(exc))))[:600]
        raise FetchError(classify(name, str(exc), video_id), detail)

    segments = build_segments(rows)
    if not segments:
        raise FetchError("NO_CAPTIONS", "the transcript came back empty")
    return {
        "method": "youtube-transcript-api",
        "language": getattr(transcript, "language_code", None),
        "auto_generated": bool(getattr(transcript, "is_generated", False)),
        "segments": segments,
    }


# ---------------------------------------------------------------- method 2


def find_ytdlp():
    exe = shutil.which("yt-dlp")
    if exe:
        return [exe]
    try:
        import yt_dlp  # noqa: F401
        return [sys.executable, "-m", "yt_dlp"]
    except Exception:  # missing, or too new for this Python
        return None


def parse_json3(path):
    with open(path, encoding="utf-8") as fh:
        data = json.load(fh)
    rows = []
    for event in data.get("events", []):
        segs = event.get("segs")
        if not segs:
            continue
        text = "".join(s.get("utf8", "") for s in segs)
        rows.append((event.get("tStartMs", 0) / 1000.0, event.get("dDurationMs", 0) / 1000.0, text))
    return rows


def vtt_time(stamp):
    parts = stamp.strip().replace(",", ".").split(":")
    seconds = 0.0
    for part in parts:
        seconds = seconds * 60 + float(part)
    return seconds


def parse_vtt(path):
    """Plain VTT parser. YouTube's auto captions repeat lines as they scroll;
    build_segments() drops the exact repeats."""
    with open(path, encoding="utf-8") as fh:
        blocks = re.split(r"\n\s*\n", fh.read())
    rows = []
    for block in blocks:
        lines = [l for l in block.strip().splitlines() if l.strip()]
        timing = next((l for l in lines if "-->" in l), None)
        if not timing:
            continue
        start_s, end_s = timing.split("-->")[:2]
        start = vtt_time(start_s)
        end = vtt_time(end_s.split()[0])
        text_lines = lines[lines.index(timing) + 1:]
        for line in text_lines:
            line = re.sub(r"<[^>]+>", "", line)
            rows.append((start, max(end - start, 0), line))
    return rows


def fetch_with_ytdlp(video_id, timeout=150):
    """Caption download through yt-dlp, into a temp folder that is then deleted."""
    base = find_ytdlp()
    if not base:
        raise FetchError("MISSING_PACKAGE", "yt-dlp is not installed")
    url = "https://www.youtube.com/watch?v=" + video_id
    with tempfile.TemporaryDirectory(prefix="ytu-captions-") as tmp:
        cmd = base + [
            "--ignore-config", "--no-cache-dir",
            "--no-update", "--no-warnings", "--no-progress", "--no-playlist",
            "--skip-download", "--ignore-no-formats-error", "--no-simulate",
            "--write-subs", "--write-auto-subs",
            "--sub-langs", "en,en-orig,en-US,en-GB",
            "--sub-format", "json3/vtt/best",
            "--print", "%(title)s\t%(channel)s",
            "-o", os.path.join(tmp, "%(id)s.%(ext)s"),
            "--", url,
        ]
        try:
            proc = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=timeout)
        except subprocess.TimeoutExpired:
            raise FetchError("NETWORK", "yt-dlp timed out after %d seconds" % timeout)
        out = proc.stdout.decode("utf-8", "replace")
        err = proc.stderr.decode("utf-8", "replace")

        files = sorted(os.listdir(tmp))
        caption = None
        for lang in ("en-orig", "en", "en-US", "en-GB"):
            for ext in ("json3", "vtt"):
                name = "%s.%s.%s" % (video_id, lang, ext)
                if name in files:
                    caption = (lang, ext, os.path.join(tmp, name))
                    break
            if caption:
                break
        if caption is None:
            leftovers = [f for f in files if f.endswith((".json3", ".vtt"))]
            if leftovers:
                name = leftovers[0]
                caption = (name.split(".")[-2], name.split(".")[-1], os.path.join(tmp, name))

        if caption is None:
            tail = clean_text(err)[-600:] or "yt-dlp found no English captions"
            kind = classify("", err, video_id)
            if kind == "UNKNOWN" and ("no subtitles" in err.lower() or not err.strip()):
                kind = "NO_CAPTIONS"
            raise FetchError(kind, "yt-dlp: " + tail)

        lang, ext, path = caption
        try:
            rows = parse_json3(path) if ext == "json3" else parse_vtt(path)
        except Exception as exc:
            raise FetchError("UNKNOWN", "could not read the caption file: %s: %s" % (
                type(exc).__name__, clean_text(str(exc))[:300]))
        segments = build_segments(rows)
        if not segments:
            raise FetchError("NO_CAPTIONS", "yt-dlp downloaded an empty caption file")

    title, channel = None, None
    first = out.strip().splitlines()[:1]
    if first and "\t" in first[0]:
        title, channel = first[0].split("\t", 1)
    return {
        "method": "yt-dlp",
        "language": lang.replace("-orig", ""),
        "auto_generated": None,
        "segments": segments,
        "title": title if title and title != "NA" else None,
        "channel": channel if channel and channel != "NA" else None,
    }


# ---------------------------------------------------------------- driver


def run(video_id, method="auto", retry_wait=20):
    attempts = []
    meta = fetch_metadata(video_id)

    def ok(result):
        segments = result["segments"]
        last = segments[-1]
        total = last["start"] + last["duration"]
        return {
            "ok": True,
            "video_id": video_id,
            "video_url": "https://www.youtube.com/watch?v=" + video_id,
            "title": meta.get("title") or result.get("title"),
            "channel": meta.get("channel") or result.get("channel"),
            "method": result["method"],
            "language": result.get("language"),
            "auto_generated": result.get("auto_generated"),
            "segment_count": len(segments),
            "total_duration_seconds": round(total, 2),
            "duration_hms": hms(total),
            "attempts": attempts,
            "transcript_text": " ".join(s["text"] for s in segments),
            "segments": segments,
        }

    api_error = None
    if method in ("auto", "api"):
        tries = 2 if method == "auto" else 1
        for attempt in range(tries):
            try:
                result = fetch_with_api(video_id)
                attempts.append({"method": "youtube-transcript-api", "result": "ok"})
                return ok(result)
            except FetchError as exc:
                attempts.append({"method": "youtube-transcript-api", "result": exc.error_type, "detail": exc.detail})
                api_error = exc
                if exc.error_type == "BLOCKED" and attempt + 1 < tries:
                    time.sleep(retry_wait)  # one polite pause, never a loop
                    continue
                break
        # These answers are final. Asking yt-dlp too would only add requests.
        if api_error and api_error.error_type in ("NO_CAPTIONS", "NETWORK", "AGE_RESTRICTED"):
            return fail(video_id, meta, api_error.error_type, attempts)

    if method in ("auto", "ytdlp"):
        try:
            result = fetch_with_ytdlp(video_id)
            attempts.append({"method": "yt-dlp", "result": "ok"})
            return ok(result)
        except FetchError as exc:
            attempts.append({"method": "yt-dlp", "result": exc.error_type, "detail": exc.detail})

    kinds = [a["result"] for a in attempts if a["result"] != "ok"]
    for preferred in ("BLOCKED", "NETWORK", "AGE_RESTRICTED", "VIDEO_UNAVAILABLE", "NO_CAPTIONS"):
        if preferred in kinds:
            return fail(video_id, meta, preferred, attempts)
    if kinds and all(k == "MISSING_PACKAGE" for k in kinds):
        return fail(video_id, meta, "MISSING_PACKAGE", attempts)
    return fail(video_id, meta, "UNKNOWN", attempts)


def fail(video_id, meta, error_type, attempts):
    note = None
    if error_type == "VIDEO_UNAVAILABLE" and meta.get("title"):
        # YouTube's public oEmbed page knows this video, yet the transcript
        # requests were told "unavailable". That pattern usually means YouTube
        # is treating this computer as a bot, not that the video is gone.
        error_type = "BLOCKED"
        note = ("YouTube's public page lists this video, so 'unavailable' most likely "
                "means YouTube is treating this computer as a bot.")
    return {
        "ok": False,
        "note": note,
        "error_type": error_type,
        "error": MESSAGES[error_type],
        "next_step": NEXT_STEPS[error_type],
        "video_id": video_id,
        "video_url": "https://www.youtube.com/watch?v=" + video_id,
        "title": meta.get("title"),
        "channel": meta.get("channel"),
        "attempts": attempts,
    }


def as_text(result, chunk_seconds=30):
    if not result.get("ok"):
        return "\n".join([
            "TRANSCRIPT NOT AVAILABLE: %s" % result["error_type"],
            "Video: %s" % (result.get("title") or result["video_url"]),
            result["error"],
            "Next step: %s" % result["next_step"],
        ])
    kind = {True: "auto-generated", False: "human-made"}.get(result.get("auto_generated"), "captions")
    lines = [
        "TITLE: %s" % (result.get("title") or "(unknown)"),
        "CHANNEL: %s" % (result.get("channel") or "(unknown)"),
        "URL: %s" % result["video_url"],
        "METHOD: %s | LANGUAGE: %s (%s) | LENGTH: %s | LINES: %d" % (
            result["method"], result.get("language") or "?", kind,
            result["duration_hms"], result["segment_count"]),
        "",
    ]
    bucket, bucket_start = [], None
    for seg in result["segments"]:
        if bucket_start is None:
            bucket_start = seg["start"]
        if seg["start"] - bucket_start >= chunk_seconds and bucket:
            lines.append("[%s] %s" % (hms(bucket_start), " ".join(bucket)))
            bucket, bucket_start = [], seg["start"]
        bucket.append(seg["text"])
    if bucket:
        lines.append("[%s] %s" % (hms(bucket_start), " ".join(bucket)))
    return "\n".join(lines)


def main(argv=None):
    parser = argparse.ArgumentParser(description="Print a YouTube video's transcript (read-only).")
    parser.add_argument("url", help="YouTube link or 11-character video ID")
    parser.add_argument("--format", choices=["json", "text"], default="json")
    parser.add_argument("--method", choices=["auto", "api", "ytdlp"], default="auto")
    parser.add_argument("--retry-wait", type=int, default=20,
                        help="seconds to wait before the single retry when YouTube pushes back")
    args = parser.parse_args(argv)

    try:
        video_id = extract_video_id(args.url)
    except ValueError as exc:
        print(json.dumps({"ok": False, "error_type": "BAD_INPUT", "error": str(exc),
                          "next_step": "Ask the user for the full YouTube link."}, indent=2))
        return 2

    try:
        result = run(video_id, method=args.method, retry_wait=max(0, args.retry_wait))
    except Exception as exc:  # last-resort guard: always answer in the same JSON shape
        result = fail(video_id, {}, "UNKNOWN", [{
            "method": "script", "result": "UNKNOWN",
            "detail": "%s: %s" % (type(exc).__name__, clean_text(str(exc))[:400]),
        }])
    if args.format == "text":
        print(as_text(result))
    else:
        print(json.dumps(result, indent=2, ensure_ascii=False))
    return 0 if result.get("ok") else 1


if __name__ == "__main__":
    sys.exit(main())
