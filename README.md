# HamodIDM | Python media download utility

A command-line utility for saving authorized online media using Python, yt-dlp and FFmpeg. Originally developed as a personal software project; recent maintenance changes are AI-assisted.

[![Tests](https://github.com/itshamodi2005/HamodIDM/actions/workflows/tests.yml/badge.svg)](https://github.com/itshamodi2005/HamodIDM/actions/workflows/tests.yml)

## Features

- Interactive terminal prompts, output directory selection and download progress.
- HTTP(S) input validation and readable error handling in the current source.
- FFmpeg merging when available. Output format depends on the available media streams.
- Only download media you own or have permission to save; respect the applicable terms and copyright.

## Run from source

Python 3.11 recommended. Install FFmpeg separately and ensure its executables are on PATH, or provide the existing bundled directory locally.

```bash
python -m pip install -r requirements.txt
python my_idm.py
```

The default downloads directory is relative to the current working directory.

## Windows release

The original [v1.0.0 release](https://github.com/itshamodi2005/HamodIDM/releases/tag/v1.0.0) includes a Windows executable. It predates the recent source changes and has not been rebuilt or independently verified in this update. Do not treat it as a tested build of the current code.

The existing PyInstaller specification expects local FFmpeg and FFprobe Windows binaries in the ffmpeg_bin directory. Follow their applicable redistribution license terms before packaging.

## Automated checks

```bash
python -m unittest discover -s tests -v
```

Tests validate input handling, download configuration and mocked downloader calls. They do not download media or validate the packaged executable.

## Author

Mohamad Abbas · [Portfolio](https://itshamodi2005.github.io/portfolio-website/)
