
from decimal import Decimal


def calculate_amount(vaccine_type, qty, home):

    qty = int(qty)

    if vaccine_type == 1:
        amount = Decimal('900.00') * qty

    elif vaccine_type == 2:
        amount = (
            Decimal('1500.00') +
            Decimal('1200.00') * (qty - 1)
        )

    elif vaccine_type == 3:
        amount = (
            Decimal('2500.00') * qty
        )

        amount = amount * Decimal('0.90')

    else:
        raise ValueError('Invalid vaccine type')

    if home:
        amount += Decimal('400.00')

    return amount.quantize(Decimal('0.01'))
