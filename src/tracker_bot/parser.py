from decimal import Decimal, InvalidOperation

from tracker_bot.exceptions.parsing import InsufficientArgsError, InvalidAmountError


def is_decimal(s: str) -> bool:
    try:
        dec = Decimal(s)
        return dec.is_finite()
    except InvalidOperation:
        return False


def parse_expense(message: str, time: str) -> dict[str, str | None]:
    PAYMENT_METHODS = ["cash", "bank"]

    message_list = message.split(" ")
    content = message_list[1:]  # first word is the command, so it's ignored

    if len(content) < 2:
        raise InsufficientArgsError("Insufficient number of arguments")

    result = {}
    NAME = []
    AMOUNT = 0
    SPENT_AT = time

    for part in content:
        if is_decimal(part):
            AMOUNT = part.strip()
        elif part.lower() in PAYMENT_METHODS:
            result["payment_method"] = part.lower().strip()
        else:
            NAME.append(part.strip())

    if AMOUNT == 0:
        raise InvalidAmountError("Invalid amount provided")

    NAME = " ".join(NAME).strip()

    result["name"] = NAME
    result["amount"] = AMOUNT
    result["spent_at"] = SPENT_AT

    return result
