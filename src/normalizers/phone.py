import phonenumbers


def normalize_phone(phone: str) -> str | None:
    """
    Convert phone number to E.164 format.
    Returns None if invalid.
    """

    try:
        parsed = phonenumbers.parse(phone, "IN")

        if phonenumbers.is_valid_number(parsed):
            return phonenumbers.format_number(
                parsed,
                phonenumbers.PhoneNumberFormat.E164
            )

    except:
        pass

    return None
