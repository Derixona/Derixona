"""Offline checks for profile data generation and README artwork integrity."""
import importlib.util
import json
import tempfile
import unittest
from datetime import date, timedelta
from pathlib import Path
from unittest.mock import patch
import re
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('activity', ROOT / 'scripts/update_activity.py')
activity = importlib.util.module_from_spec(spec)
spec.loader.exec_module(activity)


class ProfileTests(unittest.TestCase):
    def test_all_readme_artwork_exists_and_is_safe_svg(self):
        images = re.findall(r'(?:src|srcset)="(assets/[^\"]+)"', (ROOT / 'README.md').read_text())
        self.assertGreater(len(images), 20)
        for image in images:
            with self.subTest(image=image):
                path = ROOT / image
                self.assertTrue(path.is_file())
                node = ET.parse(path).getroot()
                self.assertEqual(node.tag, '{http://www.w3.org/2000/svg}svg')
                self.assertIsNotNone(node.find('{http://www.w3.org/2000/svg}title'))
                for element in node.iter():
                    self.assertNotIn(element.tag.rsplit('}', 1)[-1], ['script', 'foreignObject'])
                    self.assertTrue(all(not key.lower().startswith('on') for key in element.attrib))

    def test_code_rain_is_script_free_and_falls_downward(self):
        svg = (ROOT / 'assets/code-rain.svg').read_text()
        ET.fromstring(svg)
        self.assertIn('transform: translateY(-420px)', svg)
        self.assertIn('transform: translateY(375px)', svg)
        self.assertIn('prefers-reduced-motion: reduce', svg)
        self.assertIn('animation: none', svg)
        self.assertNotIn('<script', svg)
        self.assertNotIn('foreignObject', svg)
        self.assertGreater(svg.count('class="stream"'), 30)
        workflow = (ROOT / '.github/workflows/update-profile.yml').read_text()
        self.assertNotIn('code-rain.svg', workflow)
        fallback = (ROOT / 'assets/code-rain-static.svg').read_text()
        ET.fromstring(fallback)
        self.assertNotIn('animation: fall', fallback)
        self.assertIn('srcset="assets/code-rain-static.svg"', (ROOT / 'README.md').read_text())

    def fixture_get(self, url):
        if '/repos?' in url:
            return json.dumps([{'fork': False, 'language': 'Go'}, {'fork': False, 'language': 'Python'}, {'fork': True, 'language': 'Rust'}])
        if url.endswith('/contributions'):
            start = date(2025, 12, 7)
            return ''.join(f'<td data-date="{start + timedelta(days=i)}" data-level="{i % 5}"></td>' for i in range(365))
        return json.dumps({'login': 'Derixona', 'public_repos': 3})

    def test_real_counts_and_nonfork_language_labels_are_used(self):
        with tempfile.TemporaryDirectory() as folder, patch.object(activity, 'ASSETS', Path(folder)), patch.object(activity, 'get', self.fixture_get):
            activity.main()
            stats = (Path(folder) / 'profile-stats.svg').read_text()
            self.assertIn('3 public repositories; 2 non-fork repositories', stats)
            self.assertIn('Go + Python', stats)
            self.assertNotIn('Rust', stats)
            ET.parse(Path(folder) / 'activity.svg')

    def test_failed_calendar_keeps_last_good_assets(self):
        def broken_get(url):
            return '<html>Unavailable</html>' if url.endswith('/contributions') else self.fixture_get(url)
        with tempfile.TemporaryDirectory() as folder, patch.object(activity, 'ASSETS', Path(folder)), patch.object(activity, 'get', broken_get):
            for name in ['profile-stats.svg', 'activity.svg']:
                (Path(folder) / name).write_text('previous artwork')
            with self.assertRaises(RuntimeError):
                activity.main()
            for name in ['profile-stats.svg', 'activity.svg']:
                self.assertEqual((Path(folder) / name).read_text(), 'previous artwork')


if __name__ == '__main__':
    unittest.main()
