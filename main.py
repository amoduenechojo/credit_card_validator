from credit_card_validator import CreditCardValidator

validator = CreditCardValidator()

user_input = input("Enter card number: ")

if(validator.is_valid_card(user_input)):
    print("Valid card number")

else:
    print("Invalid card number")
