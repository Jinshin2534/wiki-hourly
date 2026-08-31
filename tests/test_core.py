import io
import json
import unittest
from unittest.mock import patch

from wiki_hourly.core import Article, fetch_random_article, notify


class Response(io.BytesIO):
    def __enter__(self):
        return self

    def __exit__(self, *args):
        self.close()


class CoreTests(unittest.TestCase):
    @patch("wiki_hourly.core.urllib.request.urlopen")
    def test_fetch_random_article(self, urlopen):
        payload = {
            "title": "猫",
            "description": "哺乳類",
            "content_urls": {"desktop": {"page": "https://ja.wikipedia.org/wiki/猫"}},
        }
        urlopen.return_value = Response(json.dumps(payload).encode())
        article = fetch_random_article("ja")
        self.assertEqual(article, Article("猫", "哺乳類", "https://ja.wikipedia.org/wiki/猫"))
        self.assertIn("ja.wikipedia.org", urlopen.call_args.args[0].full_url)

    def test_dry_run_prints_article(self):
        article = Article("猫", "哺乳類", "https://example.com")
        with patch("builtins.print") as output:
            notify(article, dry_run=True)
        output.assert_called_once_with("猫\n哺乳類\nhttps://example.com")


if __name__ == "__main__":
    unittest.main()
