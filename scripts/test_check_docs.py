from pathlib import Path
import tempfile
import unittest

from check_docs import check


class DocumentationChecks(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)

    def write(self, name, content):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content)

    def test_relative_link_and_fragment(self):
        self.write('docs/a.md', '[root](../README.md#intro)\n')
        self.write('README.md', '# Intro\n')
        self.assertEqual(check(self.root), [])

    def test_missing_target(self):
        self.write('README.md', '[missing](docs/missing.md)\n')
        self.assertIn('missing local target', check(self.root)[0])

    def test_traversal(self):
        self.write('README.md', '[outside](../outside.md)\n')
        self.assertIn('escapes repository', check(self.root)[0])

    def test_examples_and_external_links_are_ignored(self):
        self.write('README.md', '```md\n[x](missing.md)\n```\n'
                   '`[example](missing.md)`\n[web](https://example.com)\n')
        self.assertEqual(check(self.root), [])

    def test_mismatched_fence_is_not_a_close(self):
        self.write('README.md', '````md\n```\n')
        self.assertIn('unclosed code fence', check(self.root)[0])

    def test_whitespace_and_eof(self):
        self.write('README.md', '# Title  ')
        self.assertEqual(len(check(self.root)), 2)

    def test_encoded_filename(self):
        self.write('README.md', '[space](docs/a%20b.md)\n')
        self.write('docs/a b.md', '# Title\n')
        self.assertEqual(check(self.root), [])


if __name__ == '__main__':
    unittest.main()
