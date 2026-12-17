import json
import tempfile
import unittest
import zipfile
from datetime import datetime, timedelta, timezone
from pathlib import Path
from unittest.mock import patch
from scripts import operations as ops


class Operations(unittest.TestCase):
    def test_requires_authentication(self):
        ops.compare('', 'access', None)
        with self.assertRaises(ValueError):
            ops.compare('', 'access', b'{"orders":[]}')

    def test_stale_failed_or_missing_run(self):
        now=datetime.now(timezone.utc)
        record=dict(head_branch='main',status='completed',conclusion='success',updated_at=now.isoformat())
        self.assertTrue(ops.freshness([record],now))
        for runs in ([],[dict(record,conclusion='failure')],[dict(record,updated_at=(now-timedelta(days=10)).isoformat())]):
            with self.assertRaises(ValueError):
                ops.freshness(runs,now)

    def test_drift(self):
        with patch.object(ops,'read',return_value={'total':10}):
            ops.compare('', 'index', b'{"total":10}')
            with self.assertRaises(ValueError):
                ops.compare('', 'index', b'{"total":9}')

    def test_archive(self):
        with tempfile.TemporaryDirectory() as tmp, patch.object(ops,'DATA',Path(tmp)):
            f=Path(tmp)/'copy.zip'
            (Path(tmp)/'search-index.json').write_text('{}')
            ops.snapshot(['search-index.json'],f)
            with zipfile.ZipFile(f,'w') as archive:
                archive.writestr('sha256.json',json.dumps({'search-index.json':'incorrect'}))
                archive.writestr('search-index.json','{}')
            with self.assertRaises(ValueError):
                ops.verify(f)

    def test_bad_link(self):
        with patch.object(ops,'read',return_value=[['a','b']]):
            with self.assertRaises(ValueError):
                ops.compare('', 'translations', b'[[["a"],["c"]]]')

    def test_bad_path(self):
        import hashlib
        with tempfile.TemporaryDirectory() as tmp:
            f=Path(tmp)/'copy.zip'
            with zipfile.ZipFile(f,'w') as archive:
                files=['search-index.json','../escape.json']
                archive.writestr('sha256.json',json.dumps({k:hashlib.sha256(b'{}').hexdigest() for k in files}))
                for k in files:archive.writestr(k,'{}')
            with self.assertRaisesRegex(ValueError,'Onveilig'):
                ops.verify(f)
