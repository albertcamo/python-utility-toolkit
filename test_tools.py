import tempfile
import unittest
from pathlib import Path
from calculator import calculate
from password_generator import generate_password, ALPHABET
from file_organizer import plan_moves, organize
from unit_converter import convert


class UtilityTests(unittest.TestCase):
    def test_calculator(self):
        self.assertEqual(calculate(12, '*', 4), 48)
        with self.assertRaises(ZeroDivisionError):
            calculate(1, '/', 0)

    def test_password(self):
        password = generate_password(20)
        self.assertEqual(len(password), 20)
        self.assertTrue(set(password) <= set(ALPHABET))
        with self.assertRaises(ValueError):
            generate_password(5)

    def test_converter(self):
        self.assertAlmostEqual(convert(1, 'mi', 'km'), 1.609344)
        with self.assertRaises(ValueError):
            convert(1, 'm', 'kg')

    def test_organizer(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            source = root / 'note.txt'
            source.write_text('sample')
            target = root / 'documents' / 'note.txt'
            self.assertEqual(list(plan_moves(root)), [(source, target)])
            organize(root)
            self.assertTrue(source.exists())
            self.assertFalse(target.exists())
            organize(root, apply=True)
            self.assertFalse(source.exists())
            self.assertEqual(target.read_text(), 'sample')
            source.write_text('new sample')
            self.assertEqual(list(plan_moves(root)), [])


if __name__ == '__main__':
    unittest.main()
