import unittest

from tweetclaw_import import parse_tweetclaw_export


class TweetClawImportTests(unittest.TestCase):
    def test_nested_json_export(self):
        raw = b'{"tweets":[{"tweet":{"text":"AAPL earnings look strong"}}]}'

        texts = parse_tweetclaw_export(raw, "tweetclaw.json")

        self.assertEqual(texts, ["AAPL earnings look strong"])

    def test_jsonl_export(self):
        raw = b'{"full_text":"First signal"}\n{"data":{"content":"Second signal"}}\n'

        texts = parse_tweetclaw_export(raw, "tweetclaw.jsonl")

        self.assertEqual(texts, ["First signal", "Second signal"])

    def test_csv_export(self):
        raw = b"tweet_text,likes\nMarket is cautious,5\nPositive product launch,11\n"

        texts = parse_tweetclaw_export(raw, "tweetclaw.csv")

        self.assertEqual(texts, ["Market is cautious", "Positive product launch"])


if __name__ == "__main__":
    unittest.main()
