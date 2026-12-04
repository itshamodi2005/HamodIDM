import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch
from my_idm import validate_url, build_options, download_video


class DownloaderTests(unittest.TestCase):
    def test_validate_url(self):
        self.assertEqual(validate_url("https://example.com/video"), "https://example.com/video")
        for value in ("", "file:///tmp/file", "https://", "https://user:pass@example.com", "https://example.com/a b"):
            with self.subTest(value=value), self.assertRaises(ValueError):
                validate_url(value)

    def test_options(self):
        options = build_options("downloads")
        self.assertTrue(options["noplaylist"])
        self.assertIn("%(id)s", options["outtmpl"])

    @patch("my_idm.yt_dlp.YoutubeDL")
    def test_download_without_network(self, downloader):
        instance = downloader.return_value.__enter__.return_value
        instance.download.return_value = 0
        with TemporaryDirectory() as root:
            path = Path(root) / "output"
            self.assertEqual(download_video("https://example.com/video", path), 0)
            self.assertTrue(path.is_dir())
            instance.download.assert_called_once_with(["https://example.com/video"])

    @patch("my_idm.yt_dlp.YoutubeDL")
    def test_invalid_input_never_starts_download(self, downloader):
        with self.assertRaises(ValueError):
            download_video("file:///example")
        downloader.assert_not_called()


if __name__ == "__main__":
    unittest.main()
