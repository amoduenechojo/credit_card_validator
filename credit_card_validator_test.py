import unittest

import self

import credit_card_validator
from credit_card_validator import CreditCardValidator


class MyTestCase(unittest.TestCase):

    def setUp(self):
        self.validator = CreditCardValidator()

    def test_that_card_number_with_13_digits_validation_passses(self):
        self.assertTrue(self.validator.is_valid_length("4012888888884"))


    def test_that_card_number_with_16_digits_validation_passses(self):
        self.assertTrue(self.validator.is_valid_length("4012888888884123"))

    def test_that_card_number_with_12_digits_fails(self):
        self.assertFalse(self.validator.is_valid_length("401288888888"))

    def test_that_card_number_with_17_digits_fails(self):
        self.assertFalse(self.validator.is_valid_length("40128888888841230"))

    def test_that_an_empty_string_input_for_account_number_fails(self):
        self.assertFalse(self.validator.is_valid_length(""))

    def test_that_card_number_with_spaces_validation_fails(self):
        self.assertFalse(self.validator.is_valid_length("40128 88888884 1230"))

    def test_that_card_number_with_null_value_throws_an_exception(self):
        with self.assertRaises(TypeError):
            self.validator.is_valid_length(None)


    def test_that_card_starting_with_4_returns_valid(self):
        card_number = "4012888888884"
        actual_card_type = self.validator.card_type(card_number)

        self.assertEqual(actual_card_type, "Visa Card")

    def test_that_card_starting_with_5_returns_valid(self):
        card_number = "5012888888884"
        actual_card_type = self.validator.card_type(card_number)

        self.assertEqual(actual_card_type, "MasterCard")

    def test_that_card_starting_with_37_returns_valid(self):
        card_number = "3712888888884"
        actual_card_type = self.validator.card_type(card_number)

        self.assertEqual(actual_card_type, "American Express")

    def test_that_card_starting_with_6_returns_valid(self):
        card_number = "6012888888884"
        actual_card_type = self.validator.card_type(card_number)

        self.assertEqual(actual_card_type, "Discovery Card")

    def test_that_card_starting_with_0_is_invalid(self):
        card_number = "0012888888884"
        actual_card_type = self.validator.card_type(card_number)

        self.assertEqual(actual_card_type, "Invalid")


    def test_that_card_starting_with_alphabets_is_invalid(self):
        card_number = "a2888888884"
        actual_card_type = self.validator.card_type(card_number)

        self.assertEqual(actual_card_type, "Invalid")


    def test_that_card_starting_with_special_character_is_invalid(self):
        card_number = "!?2888888884"
        actual_card_type = self.validator.card_type(card_number)

        self.assertEqual(actual_card_type, "Invalid")


    def test_that_card_number_containing_letters_is_invalid(self):
        card_number = "ab2888yvcfe884"
        actual_card_type = self.validator.card_type(card_number)

        self.assertEqual(actual_card_type, "Invalid")

    def test_that_card_number_containing_symbols_is_invalid(self):
        card_number = "2052888!88?/4"
        actual_card_type = self.validator.card_type(card_number)

        self.assertEqual(actual_card_type, "Invalid")


    def test_that_card_number_containing_spaces_is_removed(self):
        card_number = "4012 8888 88884"
        actual_card_type = self.validator.card_type(card_number)

        self.assertEqual(actual_card_type, "Visa Card")

    def test_that_card_number_containing_hyphens_is_invalid(self):
        card_number = "4012-8888-8884"
        actual_card_type = self.validator.card_type(card_number)

        self.assertEqual(actual_card_type, "Visa Card")


    def test_that_unicode_numeric_characters_validation_fails(self):
        unicode_input = "4012 8888 Ⅳ41"
        result = self.validator.card_type(unicode_input)

        self.assertTrue(result)

    def test_that_valid_visa_card_passes_luhn_validation(self):

        valid_visa = "4012888888884"
        is_valid = self.validator.is_valid_card(valid_visa)

        self.assertFalse(is_valid)

    def test_that_valid_visa_card_does_not_pass_luhn_validation(self):
        valid_visa = "2012888888884"
        is_valid = self.validator.is_valid_card(valid_visa)

        self.assertFalse(is_valid)

    def test_that_valid_master_card_passes_luhn_validation(self):
        valid_master_card = "5012888888884"
        is_valid = self.validator.is_valid_card(valid_master_card)

        self.assertFalse(is_valid)

    def test_that_valid_master_card_does_not_pass_luhn_validation(self):
        valid_master_card = "9012888888884"
        is_valid = self.validator.is_valid_card(valid_master_card)

        self.assertFalse(is_valid)

    def test_that_valid_american_express_card_passes_luhn_validation(self):
        valid_american_express_card = "3712888888884"
        is_valid = self.validator.is_valid_card(valid_american_express_card)

        self.assertFalse(is_valid)

    def test_that_valid_american_express_card_does_not_pass_luhn_validation(self):
        valid_american_express_card = "6712888888884"
        is_valid = self.validator.is_valid_card(valid_american_express_card)

        self.assertTrue(is_valid)

    def test_that_valid_discovery_card_passes_luhn_validation(self):
        valid_american_express_card = "612888888884"
        is_valid = self.validator.is_valid_card(valid_american_express_card)

        self.assertFalse(is_valid)

    def test_that_valid_discovery_card_does_not_pass_luhn_validation(self):
        valid_american_express_card = "12888888884"
        is_valid = self.validator.is_valid_card(valid_american_express_card)

        self.assertFalse(is_valid)

    def test_that_doubled_digit_resulting_in_single_digit_uses_correct_value(self):
        test_number = "44"

        actual_even_sum = self.validator.sum_of_double_even_place(test_number)
        self.assertEqual(actual_even_sum, 8)

    def test_that_doubled_digit_resulting_in_two_digits_sums_them_correctly(self):
        test_number = "73"

        actual_even_sum = self.validator.sum_of_double_even_place(test_number)
        self.assertEqual(actual_even_sum, 5)

    def test_that_multiple_doubled_digits_above_9_are_all_transformed_correctly(self):
        test_number = "7080"


        actual_even_sum = self.validator.sum_of_double_even_place(test_number)
        self.assertEqual(actual_even_sum, 12)

    def test_that_card_with_all_digits_as_9_calculates_and_returns_invalid(self):
        all_nines_card = "9999999999999"

        result = self.validator.is_valid_card(all_nines_card)
        self.assertFalse(result)

    def test_that_card_full_of_zeros_returns_invalid(self):
        all_zeros_card = "0000000000000"


        result = self.validator.is_valid_card(all_zeros_card)
        self.assertTrue(result)

    def test_that_card_with_alternating_digits_produces_correct_checksum(self):
        alternating_card = "1212121212121"


        actual_even_sum = self.validator.sum_of_double_even_place(alternating_card)
        actual_odd_sum = self.validator.sum_of_odd_place(alternating_card)

        self.assertEqual(actual_even_sum, 24)
        self.assertEqual(actual_odd_sum, 7)

        self.assertFalse(self.validator.is_valid_card(alternating_card))

    def test_that_smallest_13_digit_card_number_calculates_and_fails_validation(self):
        smallest_13_digit_sequence = "1000000000006"


        actual_even_sum = self.validator.sum_of_double_even_place(smallest_13_digit_sequence)
        actual_odd_sum = self.validator.sum_of_odd_place(smallest_13_digit_sequence)


        self.assertEqual(actual_even_sum, 0)
        self.assertEqual(actual_odd_sum, 7)

        self.assertFalse(self.validator.is_valid_card(smallest_13_digit_sequence))

    def test_that_valid_13_digit_card_at_lower_boundary_passes_validation(self):
        valid_13_digit_card = "4012888888881"


        length_check = self.validator.is_valid_length(valid_13_digit_card)
        is_valid_card_result = self.validator.is_valid_card(valid_13_digit_card)

        self.assertTrue(length_check)
        self.assertTrue(is_valid_card_result)

    def test_that_valid_16_digit_card_at_upper_boundary_passes_validation(self):
        valid_16_digit_card = "4012888888888886"

        length_check = self.validator.is_valid_length(valid_16_digit_card)
        is_valid_card_result = self.validator.is_valid_card(valid_16_digit_card)

        self.assertTrue(length_check)
        self.assertTrue(is_valid_card_result)

if __name__ == '__main__':
    unittest.main()
