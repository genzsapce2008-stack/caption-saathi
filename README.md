# Caption Saathi 🎬

Turn a Hindi / Hinglish video script into timed **SRT subtitles** — free, offline, no sign-up.

Built for short-form creators (Instagram Reels, YouTube Shorts) who write scripts in Hindi or Hinglish and don't want to pay for caption tools.

## Phone version (no computer needed)

Open `index.html` in any phone browser, paste your Hindi script, tap **Captions banao**, copy or download the SRT. Works offline.

## Quick start (computer)

```bash
python3 caption_saathi.py script.txt --out subtitles.srt
```

Your `script.txt`:

```
पूरे गाँव की थाली में मांस था। सिर्फ़ मेरी थाली में रोटी थी। अम्मा ने कान में कहा, पलक मत झपकाना।
```

Output `subtitles.srt`:

```
1
00:00:00,000 --> 00:00:02,571
पूरे गाँव की थाली में मांस

2
00:00:02,571 --> 00:00:04,286
था। सिर्फ़ मेरी थाली में
...
```

Upload the `.srt` to YouTube, or import it into CapCut / Premiere as captions.

## Options

| Flag | Default | Meaning |
|---|---|---|
| `--out` | `subtitles.srt` | Output file |
| `--wpm` | `140` | Speaking speed (words per minute) used for timing |
| `--max-words` | `6` | Max words per subtitle line |
| `--format` | `srt` | `srt` plain, `ass` word-by-word karaoke highlight |

## Why

Most caption tools are paid, English-first, or need your video uploaded to a server. Caption Saathi runs on your own computer, understands Hindi sentence endings (।), and needs nothing but Python 3.

## Roadmap

- [x] Word-by-word karaoke-style captions (`--format ass`)
- [ ] Auto-timing from audio (Whisper)
- [ ] Roman Hindi → Devanagari conversion

## License

MIT — free to use, copy, and improve.
