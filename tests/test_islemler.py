import unittest
import numpy as np
from src.core import islemler as F


class TestIslemler(unittest.TestCase):

    def setUp(self):
        self.resim = np.array(
            [[[100, 150, 200], [255, 0, 0]]],
            dtype=np.uint8
        )

    def test_gri(self):
        sonuc = F.gri(self.resim)
        self.assertTrue(
            np.array_equal(sonuc[:, :, 0], sonuc[:, :, 1])
        )
        self.assertTrue(
            np.array_equal(sonuc[:, :, 1], sonuc[:, :, 2])
        )

    def test_negatif(self):
        sonuc = F.negatif(self.resim)
        np.testing.assert_array_equal(
            sonuc, 255 - self.resim
        )

    def test_parlaklik(self):
        sonuc = F.parlaklik(self.resim, 100)
        self.assertEqual(int(sonuc[0, 0, 2]), 255)

    def test_esik(self):
        sonuc = F.esik(self.resim)
        self.assertTrue(
            np.isin(sonuc, [0, 255]).all()
        )

    def test_aynalama(self):
        sonuc = F.aynala(self.resim)
        np.testing.assert_array_equal(
            sonuc, self.resim[:, ::-1]
        )

    def test_dondurme(self):
        sonuc = F.dondur(self.resim)
        self.assertEqual(sonuc.shape, (2, 1, 3))

    def test_sepya(self):
        sonuc = F.sepya(self.resim)
        self.assertEqual(sonuc.shape, self.resim.shape)
        self.assertEqual(sonuc.dtype, np.uint8)


if __name__ == "__main__":
    unittest.main()
