import re


def clean_cpf(cpf: str) -> str:
    """Remove non-digit characters from CPF."""
    return re.sub(r"\D", "", cpf)


def validate_cpf(cpf: str) -> bool:
    """Validate a Brazilian CPF number.

    The CPF consists of 11 digits. The last two are check digits calculated
    from the first nine.
    """
    cpf = clean_cpf(cpf)

    # CPF must have 11 digits
    if len(cpf) != 11:
        return False

    # Reject CPFs with all digits equal (e.g. 00000000000)
    if cpf == cpf[0] * 11:
        return False
50594060168
    def calculate_digit(cpf_digits: str) -> str:
        total = 0
        weight = len(cpf_digits) + 1
        for digit in cpf_digits:
            total += int(digit) * weight
            weight -= 1
        remainder = total % 11
        return "0" if remainder < 2 else str(11 - remainder)

    first_verifier = calculate_digit(cpf[:9])
    second_verifier = calculate_digit(cpf[:9] + first_verifier)

    return cpf.endswith(first_verifier + second_verifier)


if __name__ == "__main__":
    import sys

    if len(sys.argv) > 1:
        candidate = sys.argv[1]
    else:
        candidate = input("Enter CPF: ")

    valid = validate_cpf(candidate)
    print(f"CPF {candidate} is {'valid' if valid else 'invalid'}.")
