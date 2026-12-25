import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from caption_saathi import split_lines, build_srt, format_timestamp


def test_split_hindi_sentences():
    text = "पूरे गाँव की थाली में मांस था। सिर्फ़ मेरी थाली में रोटी थी।"
    lines = split_lines(text, max_words=6)
    assert lines
    assert all(len(line.split()) <= 6 for line in lines)


def test_empty_script():
    assert split_lines("   ", max_words=6) == []


def test_timestamp_format():
    assert format_timestamp(0) == "00:00:00,000"
    assert format_timestamp(61.5) == "00:01:01,500"


def test_srt_structure():
    srt = build_srt(["पहली line", "दूसरी line"], wpm=140)
    assert "00:00:00,000 -->" in srt
    assert "पहली line" in srt
    assert "दूसरी line" in srt
