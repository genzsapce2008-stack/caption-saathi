#!/usr/bin/env python3
"""Caption Saathi — turn a Hindi/Hinglish script into timed SRT subtitles.

Made for short-form creators (Reels/Shorts) who write scripts in Hindi or
Hinglish and need ready-to-upload subtitles without paid tools.

Usage:
    python3 caption_saathi.py script.txt --out subtitles.srt
    python3 caption_saathi.py script.txt --wpm 150 --max-words 6
"""

import argparse
import re
import sys


def split_lines(text, max_words):
    """Split script text into short subtitle lines."""
    text = re.sub(r"\s+", " ", text.strip())
    if not text:
        return []
    # Split on sentence enders (Hindi danda included), keep it simple.
    sentences = re.split(r"(?<=[।.!?])\s+", text)
    lines = []
    for sentence in sentences:
        words = sentence.split()
        for i in range(0, len(words), max_words):
            chunk = " ".join(words[i:i + max_words]).strip()
            if chunk:
                lines.append(chunk)
    return lines


def format_timestamp(seconds):
    ms = int(round(seconds * 1000))
    h, ms = divmod(ms, 3600000)
    m, ms = divmod(ms, 60000)
    s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def build_srt(lines, wpm=140, min_seconds=1.2):
    """Build SRT content. Duration per line estimated from speaking speed."""
    blocks = []
    clock = 0.0
    for idx, line in enumerate(lines, start=1):
        words = len(line.split())
        duration = max(min_seconds, words / wpm * 60)
        start, end = clock, clock + duration
        blocks.append(
            f"{idx}\n{format_timestamp(start)} --> {format_timestamp(end)}\n{line}\n"
        )
        clock = end
    return "\n".join(blocks)


def build_ass(lines, wpm=140, min_seconds=1.2):
    """Build ASS subtitles with word-by-word karaoke highlighting."""
    header = (
        "[Script Info]\nTitle: Caption Saathi\nScriptType: v4.00+\n"
        "PlayResX: 1080\nPlayResY: 1920\n\n"
        "[V4+ Styles]\n"
        "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, "
        "OutlineColour, BackColour, Bold, Alignment, MarginV\n"
        "Style: Default,Arial,64,&H0000FFFF,&H00FFFFFF,&H00000000,"
        "&H64000000,1,2,240\n\n"
        "[Events]\n"
        "Format: Layer, Start, End, Style, Text\n"
    )
    events = []
    clock = 0.0
    for line in lines:
        words = line.split()
        duration = max(min_seconds, len(words) / wpm * 60)
        per_word_cs = int(duration * 100 / max(1, len(words)))
        karaoke = "".join(f"{{\\k{per_word_cs}}}{w} " for w in words).strip()
        start = format_timestamp(clock).replace(",", ".")[1:]
        end = format_timestamp(clock + duration).replace(",", ".")[1:]
        events.append(f"Dialogue: 0,{start},{end},Default,{karaoke}")
        clock += duration
    return header + "\n".join(events) + "\n"


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("script", help="Text file with your Hindi/Hinglish script")
    parser.add_argument("--out", default="subtitles.srt", help="Output SRT file")
    parser.add_argument("--wpm", type=int, default=140,
                        help="Speaking speed in words per minute (default 140)")
    parser.add_argument("--max-words", type=int, default=6,
                        help="Max words per subtitle line (default 6)")
    parser.add_argument("--format", choices=["srt", "ass"], default="srt",
                        help="srt = plain subtitles, ass = word-by-word karaoke")
    args = parser.parse_args(argv)

    with open(args.script, encoding="utf-8") as fh:
        text = fh.read()

    lines = split_lines(text, args.max_words)
    if not lines:
        print("Script file is empty.", file=sys.stderr)
        return 1

    srt = build_ass(lines, wpm=args.wpm) if args.format == 'ass' else build_srt(lines, wpm=args.wpm)
    with open(args.out, "w", encoding="utf-8") as fh:
        fh.write(srt)

    print(f"Wrote {len(lines)} subtitle lines to {args.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
