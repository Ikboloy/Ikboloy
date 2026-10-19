import unittest
import numpy as np
from core import FS, LABELS, dataset, features, simulate, spectrum, train_and_evaluate


class SignalTests(unittest.TestCase):
    def test_known_frequencies(self):
        t = np.arange(8*FS)/FS
        for i, frequency in enumerate([2, 6, 10, 20]):
            with self.subTest(frequency=frequency):
                f = features(np.sin(2*np.pi*frequency*t))
                self.assertEqual(i, int(np.argmax(f)))
                self.assertGreater(f[i], 0.95)

    def test_scale_and_offset_invariance(self):
        _, x = simulate("Alpha")
        np.testing.assert_allclose(features(x), features(9*x+500), atol=1e-10)

    def test_invalid_signals(self):
        for x in [np.zeros(1024), np.ones((4, 1024)), np.arange(20), np.full(1024, np.nan), np.full(1024, np.inf)]:
            with self.subTest(shape=x.shape), self.assertRaises(ValueError):
                features(x)

    def test_invalid_sample_rate(self):
        with self.assertRaises(ValueError):
            spectrum(np.arange(1024), fs=256)

    def test_reproducibility(self):
        np.testing.assert_array_equal(simulate("Theta", 55)[1], simulate("Theta", 55)[1])
        self.assertFalse(np.array_equal(simulate("Theta", 55)[1], simulate("Theta", 56)[1]))

    def test_disjoint_datasets(self):
        a, _ = dataset(4, 2026)
        b, _ = dataset(4, 2027)
        self.assertFalse(any(np.array_equal(x, y) for x in a for y in b))

    def test_normalization(self):
        for label in LABELS:
            f = features(simulate(label)[1])
            self.assertAlmostEqual(float(f.sum()), 1)
            self.assertTrue((f >= 0).all())

    def test_evaluation_is_complete(self):
        model, report = train_and_evaluate()
        self.assertEqual(set(model.classes_), set(LABELS))
        for key in ["test", "high_noise_stress"]:
            r = report[key]
            self.assertEqual(np.array(r["confusion_matrix"]).sum(), 160)
            self.assertTrue(0 <= r["macro_f1"] <= 1)


if __name__ == "__main__":
    unittest.main()
