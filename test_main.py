import unittest

from main import classify


class ClassifyTests(unittest.TestCase):
    def test_technical(self):
        self.assertEqual(classify("Ошибка в игре"), "technical")

    def test_payment(self):
        self.assertEqual(classify("Не проходит оплата билета"), "payment")

    def test_other(self):
        self.assertEqual(classify("Здравствуйте, подскажите часы работы"), "other")

    def test_empty_text(self):
        with self.assertRaises(ValueError):
            classify("")

    def test_too_long_text(self):
        with self.assertRaises(ValueError):
            classify("а" * 201)

    def test_wrong_type(self):
        with self.assertRaises(ValueError):
            classify(None)


if __name__ == "__main__":
    unittest.main()
