import random

def generate_luhn_card():
    digits = [4] + [random.randint(0, 9) for _ in range(14)]

    total = 0

    for i in range(15):
        current_digit = digits[-(i + 1)]

        if i % 2 == 0:
            current_digit *= 2

            if current_digit > 9:
                current_digit -= 9

        total += current_digit

    check_digit = (10 - (total % 10)) % 10

    digits.append(check_digit)

    card_number = ''.join(map(str, digits))

    print("Generated card number:", card_number)


def validate_luhn(card_number):
    digits = [int(d) for d in card_number]

    total = 0

    reversed_digits = digits[::-1]

    for i in range(len(reversed_digits)):
        current_digit = reversed_digits[i]

        if i % 2 == 1:
            current_digit *= 2

            if current_digit > 9:
                current_digit -= 9

        total += current_digit

    if total % 10 == 0:
        print("Valid card number")
    else:
        print("Invalid card number")


print("Welcome to credit card number validator and generator")

user_choice = input(
    "Select 1 to generate a credit card number and Select 2 to validate a credit card number: "
)

if user_choice == "1":
    generate_luhn_card()

elif user_choice == "2":
    card = input("Enter card number: ")
    validate_luhn(card)

else:
    print("Invalid choice")