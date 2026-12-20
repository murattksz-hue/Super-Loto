import datetime as dt
import tempfile
import unittest
from collections import Counter
from pathlib import Path

try:
    import arastirma as ar
except ModuleNotFoundError as hata:
    if hata.name not in {"ephem", "numpy", "scipy", "sklearn", "xgboost"}:
        raise
    raise unittest.SkipTest("Araştırma paketleri yüklü değil") from hata


class Deney(unittest.TestCase):
    def test_gelecek_sonuc_egitime_girmez(self):
        a = list(ar.sl.csv_oku().values())[:202]
        y = ar.np.zeros((202,60), dtype=int)
        for i, c in enumerate(a):
            y[i, ar.np.array(c["toplar"])-1] = 1
        x = ar.ozellikler(y)
        p = ar.tahminler(x,y)
        y[200:] = 1-y[200:]
        x2 = ar.ozellikler(y)
        ar.np.testing.assert_array_equal(x[200], x2[200])
        ar.np.testing.assert_allclose(p[:,0], ar.tahminler(x2,y)[:,0])
        ks = ar.uret(a[:200], x[200], p[:,0], ar.np.zeros(60), Counter())
        self.assertEqual(len(ks), 12)
        for kolon in ks.values():
            self.assertEqual(sum(ar.isabet(kolon, a[200]["toplar"]).values()), 10)

    def test_kayit(self):
        gun = dt.date(2026,12,20)
        ks = {"Rastgele": ar.bol(ar.SAYILAR)}
        with tempfile.TemporaryDirectory() as d:
            yol = Path(d)/"sanal"
            yol.mkdir()
            ar.kaydet(yol, 1, gun, ks, dt.datetime(2026,12,20,21))
            self.assertFalse(list(yol.iterdir()))
            ar.kaydet(yol, 1, gun, ks, dt.datetime(2026,12,20,21,15))
            self.assertFalse(list(yol.iterdir()))
            ar.kaydet(yol, 1, gun, ks, dt.datetime(2026,12,20,20,59,59))
            ar.kaydet(yol, 1, gun, {}, dt.datetime(2026,12,20,19))
            a = [{"tarih": str(gun), "toplar": list(range(1,7))}]
            self.assertEqual(ar.ileri(yol, a)["Rastgele"][0][6], 1)

    def test_monte(self):
        m = ar.monte(20001)
        self.assertEqual(sum(m), 20001)
        self.assertAlmostEqual(sum(m[3:])/20001, .10308, delta=.01)

    def test_hata(self):
        with self.assertRaises(ValueError):
            ar.isabet([(1,2,3,4,5,6)]*10, [])

    def test_gok(self):
        g = ar.gok(dt.date(2026,12,20), dt.time(21,30))
        self.assertEqual(g["Gün"], "Güneş")
        self.assertIn(g["Ay"], ar.BURC)

    def test_eslesme(self):
        seri = [Counter({3:1}), Counter({2:1})]
        satir = list(ar.eslesme({"Rastgele": seri, "A": seri[::-1]}))
        self.assertEqual(satir, [["A", 1, 1, 1., 1.]])

    def test_sonuc_eklenince_eski_ozellikler_sabit(self):
        y = ar.np.random.default_rng(8).integers(2, size=(300,60))
        ar.np.testing.assert_array_equal(ar.ozellikler(y[:270]), ar.ozellikler(y)[:271])
