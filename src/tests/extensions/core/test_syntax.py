# pylint: skip-file
""" Filename: test_syntax.py """

import unittest

from picounits.utilities.errors import UnbalancedDepth, ParserError
from picounits.extensions.core.syntax import ExtractionState, ExtractPairs, ExtractBrackets
from picounits.extensions.core.syntax import ExtractParentheses, QualityExtraction


class TestExtractionState(unittest.TestCase):
    """ Unit tests for testing extraction state functions """
    def test_distinguished_character(self):
        """ Initial quotes should toggle quote_char state """
        state = ExtractionState()
        state.quote_char = None
        state.index = 0
        line = '"hello'

        for characters in line:
            state.distinguished_character(characters)
            self.assertEqual(state.quote_char, '"')
    
    def test_distinguished_character_full_toggle(self):
        """ test quoted string ability to toggle quote_char on quoted line """
        state = ExtractionState()
        state.quote_char = None
        state.index = 0
        line = '"I am a quoted character"'
        
        for character in line:
            state.distinguished_character(character)
            
        self.assertIsNone(state.quote_char)

    def test_is_escaped_character_with_escaped(self):
        """ Tests extraction state with valid escaped character """
        state = ExtractionState()
        state.quote_char = None
        state.index = 0
        
        # Python encodes "\" as "\\" in source code
        line = '"1, 2, 3' + '\\',   # → "1, 2, 3\
        
        for character in line:
            escaped_state = state.is_escaped(character)
            
            if escaped_state:
                self.assertTrue(escaped_state)


class TestExtractPairs(unittest.TestCase):
    """ Unit tests for extract quality_name: value_pairs """
    def test_valid_key_value_pairs(self):
        """ Test `extract_key_value` function ability to split line on opened colon """
        items = ["test_quantity: 10 prefix(unit)", "mass: 10 m(kg)", "current: 1+1j M(A)"]
        expected = [
            ("test_quantity", "10 prefix(unit)"), ("mass", "10 m(kg)"), ("current", "1+1j M(A)")
        ]
        
        for index, item in enumerate(items):
            # Matches result with expected result
            result = ExtractPairs.extract_key_value(item)
            self.assertEqual(result, expected[index])
    
    def test_non_key_value_pairs(self):
        """ Test `extract_key_value` function ability to return `none` on non-pairs """
        items = ["test_quantity  10 prefix(unit)", "mass  10 M(m)", "speed10m(ms^-1)"]
        
        for item in items:
            result = ExtractPairs.extract_key_value(item)
            self.assertIsNone(result)
    
    def test_key_value_pairs_with_escaped_character(self):
        """ Test escaped colon is ignored and returns None"""
        line = r"item\: value prefix(unit)"
        expected = None  
        
        result = ExtractPairs.extract_key_value(line)
        self.assertEqual(result, expected)


class TestExtractBrackets(unittest.TestCase):
    """ Unit tests for Extracting content between matching bracket """
    def test_extract_content_with_no_open_bracket(self):
        """ Tests no open bracket found within the line """
        items = ["],1,2,3,4", "1+1j, 10.12, 'string']", "], ], ], ], ]"]

        for item in items:
            result = ExtractBrackets.extract_content(item)
            self.assertIsNone(result)

    def test_extract_valid_bracket(self):
        """ Tests extract content with valid brackets """
        items = ["[hello.my.together]", "[hello[son]]", "hello [son] bye"]
        expected = [["hello.my.together", 18], ["hello[son]", 11], ["son", 10]]
        
        for index, item in enumerate(items):
            raw_content, raw_index = ExtractBrackets.extract_content(item)
            exp_content, exp_index = expected[index]
            
            # Checks that the content and the end_index is correct
            self.assertEqual(raw_content, exp_content)
            self.assertEqual(raw_index, exp_index)
    
    def test_extract_with_escaped_character(self):
        """ Test escaped colon is ignored and returns the correct content """
        line = r"[item\: value prefix(unit)]"
        exp_content, exp_index = r"item\: value prefix(unit)", 26
        raw_content, raw_index = ExtractBrackets.extract_content(line)
        
        # Checks that the content and the end_index is correct
        self.assertEqual(raw_content, exp_content)
        self.assertEqual(raw_index, exp_index)

    def test_extract_with_unbalanced_depth(self):
        """ Test extract content with unbalanced depth of brackets """
        items = ["[hello.I.m.unbalanced[]", "[[I may be unbalanced", "[the cries of the carrots[]"]

        for item in items:
            with self.assertRaises(UnbalancedDepth):
                _ = ExtractBrackets.extract_content(item)
    
    def test_extract_brackets_with_escaped_character(self):
        """ Tests escaped character inside brackets is skipped """
        line = r"[\]]"
        content, end_index = ExtractBrackets.extract_content(line)

        self.assertEqual(content, r"\]")
        self.assertEqual(end_index, 3)    

class TestExtractParentheses(unittest.TestCase):
    """ Unit tests for Extracting content between matching parenthesizes """
    def test_skip_non_parentheses(self):
        """ Tests skip non parenthesized characters with a series of tests """
        items, excepted = ["(hello)", "test (test)", "test"], [0, 5, 4]
        
        for index, item in enumerate(items):
            position = ExtractParentheses.skip_non_parentheses(item, 0)
            self.assertEqual(position, excepted[index])

    def test_extract_parentheses_content(self):
        """ Tests extracting parenthesized content """
        items = ["(hello (hello))", "(hello) (hello) (hello)", "hello (hello)"]
        expected = [['hello (hello)'], ['hello', 'hello', 'hello'], ['hello']]
        
        for index, item in enumerate(items):
            result = ExtractParentheses.extract_content(item)
            self.assertEqual(result, expected[index])

    def test_extract_parentheses_content_with_escaped_character(self):
        """ Test escaped character inside parentheses triggers escape branch """
        line = r"(hello\)world)"
        exp_content = [r"hello\)world"]

        raw_content = ExtractParentheses.extract_content(line)
        self.assertEqual(raw_content, exp_content)

class TestQualityExtraction(unittest.TestCase):
    """ Unit tests for Quantity Extraction From Text """
    def test_non_string_type(self):
        """ Tests if error is raised if the input isn't a string """
        items = [False, 1, 1.021, (1+1j)]
        
        for item in items:
            with self.assertRaises(ParserError):
                _ = QualityExtraction.extract(item)

    def test_quoted_string(self):
        """ Test if quoted string returns string value without prefix or unit """
        items = ["'I am a quoted string'", '"(1+1j) u(m^2)"', "'10.12 (m)'"]
        expected = ["I am a quoted string", '(1+1j) u(m^2)', "10.12 (m)"]

        for index, item in enumerate(items):
            result, unit, prefix = QualityExtraction.extract(item)
            
            # Checks the result string is right, unit and prefix is none
            self.assertEqual(result, expected[index])
            self.assertEqual(prefix, "")
            self.assertEqual(unit, "")
    
    def test_valid_quantity_extraction(self):
        """ Test if the quantity extraction works """
        items = ["10 n(kg)", "10 k(kg*m*s^-2)", "1+1j (A)"]
        expected = [(10, 'n', 'kg'), (10, 'k', 'kg*m*s^-2'), (1+1j, ' ', 'A')]

        for index, item in enumerate(items):
            result, prefix, unit = QualityExtraction.extract(item)
            
            # Checks the result, unit and prefix is correct to expected
            self.assertEqual(result, expected[index][0])
            self.assertEqual(prefix, expected[index][1])
            self.assertEqual(unit, expected[index][2])

    def test_with_pain_text(self):
        """" Test if pain text will be passed as no prefix, no unit """
        result, prefix, unit = QualityExtraction.extract('"Hello I am william!"')
    
        self.assertEqual(result, 'Hello I am william!')
        self.assertEqual(prefix, "")
        self.assertEqual(unit, "")

    def test_list_with_single_unit(self):
        """ [1,2,3] k(kg) → list, prefix 'k', unit 'kg' """
        result, prefix, unit = QualityExtraction.extract("[1, 2, 3] k(kg)")

        self.assertEqual(result, [1, 2, 3])
        self.assertEqual(prefix, "k")
        self.assertEqual(unit, ["kg"])

    def test_list_with_multiple_units(self):
        """ [1,2] k(kg), m(m) → column-wise prefixes """
        result, prefixes, units = QualityExtraction.extract("[1, 2] k(kg), m(m)")

        self.assertEqual(result, [1, 2])
        self.assertEqual(prefixes, ["k", "m"])
        self.assertEqual(units, ["kg", "m"])

    def test_unbalanced_parentheses(self):
        """ Test unbalanced parentheses structure """
        with self.assertRaises(UnbalancedDepth):
            ExtractParentheses.extract_content("(hello")
    
    def test_list_prefix_extraction_without_prefix(self):
        """ Test prefix extraction without prefix """
        result = QualityExtraction._list_prefix_extraction("")
        self.assertEqual(result, "")
    
    def test_from_parentheses_invalid_structure(self):
        """ Tests invalid parentheses structure raises ParserError """
        line = "(kg)"
        content = ["kg"]

        with self.assertRaises(ParserError):
            QualityExtraction._from_parentheses(line, content)


if __name__ == '__main__':
    unittest.main()
    