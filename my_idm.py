import os
import yt_dlp
import sys
from colorama import Fore, Style, init
import certifi
from pathlib import Path
from urllib.parse import urlsplit
from yt_dlp.utils import DownloadError

def resource_path(rel_path: str) -> str:
    """
    Get absolute path to resource inside .exe or when running .py directly.
    """
    if getattr(sys, "frozen", False):
        base_dir = sys._MEIPASS   # PyInstaller temp folder
    else:
        base_dir = os.path.dirname(__file__)
    return os.path.join(base_dir, rel_path)

FFMPEG_DIR = resource_path("ffmpeg_bin") 
if os.path.isdir(FFMPEG_DIR):
    os.environ["PATH"] = FFMPEG_DIR + os.pathsep + os.environ.get("PATH", "")
os.environ.setdefault("SSL_CERT_FILE", certifi.where())

init(autoreset=True)
APP_NAME = "Hamodi Internet Download Manager"
VERSION = "v1.0.0"

def banner():
    print(Fore.CYAN + r"""

.---.  .---.    ____    ,---.    ,---.    ,-----.     ______     .-./`)  ______     ,---.    ,---. 
|   |  |_ _|  .'  __ `. |    \  /    |  .'  .-,  '.  |    _ `''. \ .-.')|    _ `''. |    \  /    | 
|   |  ( ' ) /   '  \  \|  ,  \/  ,  | / ,-.|  \ _ \ | _ | ) _  \/ `-' \| _ | ) _  \|  ,  \/  ,  | 
|   '-(_{;}_)|___|  /  ||  |\_   /|  |;  \  '_ /  | :|( ''_'  ) | `-'`"`|( ''_'  ) ||  |\_   /|  | 
|      (_,_)    _.-`   ||  _( )_/ |  ||  _`,/ \ _/  || . (_) `. | .---. | . (_) `. ||  _( )_/ |  | 
| _ _--.   | .'   _    || (_ o _) |  |: (  '\_/ \   ;|(_    ._) ' |   | |(_    ._) '| (_ o _) |  | 
|( ' ) |   | |  _( )_  ||  (_,_)  |  | \ `"/  \  ) / |  (_.\.' /  |   | |  (_.\.' / |  (_,_)  |  | 
(_{;}_)|   | \ (_ o _) /|  |      |  |  '. \_/``".'  |       .'   |   | |       .'  |  |      |  | 
'(_,_) '---'  '.(_,_).' '--'      '--'    '-----'    '-----'`     '---' '-----'`    '--'      '--' 
                                                                                                   

HamodIDM v1.0.0 - portable build
""")


def validate_url(url):
    """Allow only explicit HTTP(S) URLs without embedded credentials."""
    if not url or any(c.isspace() for c in url):
        raise ValueError("Enter a valid HTTP or HTTPS URL.")
    parsed = urlsplit(url)
    if parsed.scheme not in ("http", "https") or not parsed.hostname:
        raise ValueError("Enter a valid HTTP or HTTPS URL.")
    if parsed.username is not None or parsed.password is not None:
        raise ValueError("URLs containing credentials are not supported.")
    return url


def download_hook(event):
    if event.get("status") == "downloading":
        total = event.get("total_bytes") or event.get("total_bytes_estimate") or 0
        downloaded = event.get("downloaded_bytes") or 0
        if total > 0:
            percent = min(100, downloaded / total * 100)
            print(Fore.GREEN + f"\rDownloading: {percent:.2f}%", end="", flush=True)
    elif event.get("status") == "finished":
        print(Fore.MAGENTA + "\nDownload finished; processing if needed...")


def build_options(save_path):
    options = {
        "outtmpl": str(Path(save_path) / "%(title)s [%(id)s].%(ext)s"),
        "format": "bestvideo+bestaudio/best",
        "merge_output_format": "mp4",
        "noplaylist": True,
        "windowsfilenames": True,
        "progress_hooks": [download_hook],
    }
    if os.path.isdir(FFMPEG_DIR):
        options["ffmpeg_location"] = FFMPEG_DIR
    return options


def download_video(url, save_path="downloads"):
    url = validate_url(url)
    destination = Path(save_path).expanduser()
    destination.mkdir(parents=True, exist_ok=True)
    with yt_dlp.YoutubeDL(build_options(destination)) as downloader:
        return downloader.download([url])


def main():
    banner()
    try:
        save_path = input(Fore.CYAN + "Enter download folder (default: downloads): ").strip() or "downloads"
        url = input(Fore.CYAN + "Paste the video URL here: ").strip()
        validate_url(url)
        print("Only download content you are authorized to save.")
        result = download_video(url, save_path)
        if result != 0:
            print(Fore.RED + "Download did not complete successfully.")
            return 1
        print(Fore.GREEN + "\nDownload complete!")
        return 0
    except (ValueError, OSError, DownloadError) as exc:
        print(Fore.RED + f"\nDownload failed: {exc}")
        return 1
    except (KeyboardInterrupt, EOFError):
        print("\nCancelled.")
        return 130


if __name__ == "__main__":
    sys.exit(main())
