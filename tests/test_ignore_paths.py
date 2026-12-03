import re

from django.test import SimpleTestCase

from requestlogs.base import IgnorePaths


class IgnorePathsTests(SimpleTestCase):
    def test_exact_and_regex(self):
        ignore = IgnorePaths(['/foo/', re.compile(r'/baz/?')])
        self.assertTrue(ignore('/foo/'))
        self.assertTrue(ignore('/baz'))
        self.assertFalse(ignore('/foo/bar'))

    def test_several_trailing_wildcards(self):
        ignore = IgnorePaths(['/admin/*', '/api/o/*', '/health/*'])
        for path in ('/admin/login/', '/api/o/token/', '/health/live'):
            with self.subTest(path=path):
                self.assertTrue(ignore(path))
        self.assertFalse(ignore('/api/v1/items'))

    def test_several_leading_wildcards(self):
        ignore = IgnorePaths(['*/bar', '*/qux', '*.css'])
        for path in ('/a/bar', '/a/qux', '/static/site.css'):
            with self.subTest(path=path):
                self.assertTrue(ignore(path))
        self.assertFalse(ignore('/a/other'))

    def test_mixed(self):
        ignore = IgnorePaths(['/foo/', '/admin/*', '*/bar', '/api/o/*', '*/qux', re.compile(r'/baz/?')])
        for path in ('/foo/', '/admin/x', '/api/o/token/', '/z/bar', '/z/qux', '/baz'):
            with self.subTest(path=path):
                self.assertTrue(ignore(path))
        self.assertFalse(ignore('/nothing/here'))
