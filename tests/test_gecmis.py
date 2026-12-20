import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import superloto as sl


class GecmisTest(unittest.TestCase):
    def setUp(self):
        klasor = tempfile.TemporaryDirectory()
        self.addCleanup(klasor.cleanup)
        self.yol = Path(klasor.name) / "gecmis.json"
        ayar = patch.object(sl, "GECMIS_PATH", self.yol)
        ayar.start()
        self.addCleanup(ayar.stop)

    def test_kayit_kesintisi(self):
        gun = "2026-12-20"
        kayit = sl.gecmis_oku(gun)
        kayit["kolonlar"].append([1, 2, 3, 4, 5, 6])
        sl.gecmis_yaz(gun, kayit)
        with patch.object(Path, "replace", side_effect=OSError):
            with self.assertRaises(OSError):
                sl.gecmis_yaz(gun, {})
        self.assertEqual(sl.gecmis_oku(gun), kayit)
        self.assertEqual(list(self.yol.parent.iterdir()), [self.yol])

    def test_bozuk_kayit(self):
        self.yol.write_text("{")
        with self.assertRaisesRegex(SystemExit, "okunamadı"):
            sl.gecmis_oku("2026-12-20")
        self.assertEqual(self.yol.read_text(), "{")
