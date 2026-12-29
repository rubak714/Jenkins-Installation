import unittest
from unittest.mock import patch

from check import ready


class Readiness(unittest.TestCase):
    @patch("check.urlopen")
    def test_jenkins(self, request):
        page = request.return_value.__enter__.return_value
        page.status = 200
        page.headers = {"X-Jenkins": "test-version"}
        self.assertTrue(ready())

    @patch("check.urlopen")
    def test_other_web_server(self, request):
        page = request.return_value.__enter__.return_value
        page.status = 200
        page.headers = {}
        self.assertFalse(ready())

    @patch("check.urlopen", side_effect=ConnectionRefusedError())
    def test_still_starting(self, request):
        self.assertFalse(ready())
