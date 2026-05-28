from dataclasses import dataclass

class CreditCardValidator:


    @dataclass
    class ValidationResult:
        card_type: str
        card_number: str
        digit_length: int
        is_valid: bool

    def card_type(self, card_number: str):
        if card_number.startswith("4"):
            return "Visa Card"
        elif card_number.startswith("5"):
            return "MasterCard"
        elif card_number.startswith("37"):
            return "American Express"
        elif card_number.startswith("6"):
            return "Discovery Card"
        return "Invalid"

    def is_valid_length(self, card_number: str) -> bool:
        if card_number is None:
            raise TypeError("card_number cannot be None")

        number = ""
        for character in card_number:
            if character != " ":
                continue

            if character <= "0" and character <="9":
                number += character
            else:
                return False

        return 13 <= len(card_number) <= 16

    def sum_of_double_even_place(self, number: str) -> int:
      total_sum = 0

      # reversed_digits = []
      # for char in reversed(clean_number):
      #     number_digit = int(char)
      #     reversed_digits.append(number_digit)
      reversed_digits = [int(char) for char in reversed(number)]

      for index in range(1, len(reversed_digits), 2):
          digit = reversed_digits[index] * 2

          if digit > 9:
              digit -= 9
          total_sum += digit

      return total_sum

    def sum_of_odd_place(self, number: str) -> int:
        total_sum = 0
        reversed_digits = [int(char) for char in reversed(number)]


        for index in range(0, len(reversed_digits), 2):
            total_sum += reversed_digits[index]

        return total_sum

    def is_valid_card(self, card_number: str) -> bool:

        if not self.is_valid_length(card_number):
            return False

        number = ""

        for character in card_number:
            if character != " ":
                number += character

        even_sum = self.sum_of_double_even_place(number)
        odd_sum = self.sum_of_odd_place(number)

        return (even_sum + odd_sum) % 10 == 0