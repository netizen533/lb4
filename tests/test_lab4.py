import unittest
from src.lab4 import *


class TestTextAnalyzer(unittest.TestCase):
    def test_find_substring(self):
        self.assertEqual(find_substring("Hello, world!", "world"), 7)
        self.assertEqual(find_substring("abc", "z"), -1)

    def test_replace_substring(self):
        self.assertEqual(replace_substring("Hello, world!", "world", "Python"), "Hello, Python!")

    def test_split_text(self):
        self.assertEqual(split_text("Hello, world!", ", "), ["Hello", "world!"])

    def test_format_string_f(self):
        self.assertEqual(format_string_f("Alice", 30), "Мене звати Alice і мені 30 років.")

    def test_format_string_method(self):
        self.assertEqual(format_string_method("Bob", 25), "Мене звати Bob і мені 25 років.")

    def test_extract_emails(self):
        self.assertEqual(extract_emails("Contact info@example.com or support@test.com"),
                         ["info@example.com", "support@test.com"])

    def test_validate_email(self):
        self.assertTrue(validate_email("info@neoterra3000.earth"))
        self.assertFalse(validate_email("info@@x"))

    def test_validate_phone_number(self):
        self.assertTrue(validate_phone_number("+380123456789"))
        self.assertTrue(validate_phone_number("0663331133"))
        self.assertFalse(validate_phone_number("12345"))

    def test_extract_hashtags(self):
        self.assertEqual(extract_hashtags("I love #Python and #Programming"), ["#Python", "#Programming"])

    def test_extract_mentions(self):
        self.assertEqual(extract_mentions("Hello @user1 and @user2"), ["@user1", "@user2"])

    def test_count_words(self):
        self.assertEqual(count_words("This is a test sentence."), 5)

    def test_count_sentences(self):
        self.assertEqual(count_sentences("This is one. This is two! Is this three?"), 3)

    def test_type_errors(self):
        with self.assertRaises(TypeError):
            count_words(123)
        with self.assertRaises(ValueError):
            split_text("a b", "")

    def test_file_not_found(self):
        with self.assertRaises(FileNotFoundError):
            analyze_file("no_such_file.txt")


class TestVariant7(unittest.TestCase):
    def test_address_index_first(self):
        self.assertEqual(parse_address("01001, м. Київ, вул. Хрещатик, 22"),
                         {'street': 'вул. Хрещатик, 22', 'city': 'Київ', 'index': '01001'})

    def test_address_index_last(self):
        self.assertEqual(parse_address("вул. Шевченка, 5А, м. Львів, 79000"),
                         {'street': 'вул. Шевченка, 5А', 'city': 'Львів', 'index': '79000'})

    def test_address_missing_index(self):
        self.assertIsNone(parse_address("просп. Перемоги, 10, Харків")['index'])

    def test_address_errors(self):
        with self.assertRaises(ValueError):
            parse_address("   ")
        with self.assertRaises(TypeError):
            parse_address(None)

    def test_neurointerfaces_from_file(self):
        self.assertEqual(extract_neurointerfaces_from_file(), ["NI-X7"])

    def test_neurointerfaces(self):
        text = "інтерфейс NI-X7, а також NI-Y12 і знову NI-X7; QC-9000 не підходить"
        self.assertEqual(extract_neurointerfaces(text), ["NI-X7", "NI-Y12"])


if __name__ == '__main__':
    unittest.main(verbosity=2)
