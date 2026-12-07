# Shipping fees | Python and pytest

A standalone portfolio example using fictional shipping rates. The tests illustrate threshold behavior, rounding, rule precedence, and invalid input.

A standard parcel costs $4.95 to ship. Standard shipping is free from $50.00. Express shipping always costs $12.00. The subtotal is a non-negative, finite Decimal rounded to cents with ROUND_HALF_UP before checking the threshold. For example, $49.995 qualifies for free standard shipping, while $49.994 does not.

## Run on Python 3.11 or newer

From the project directory, in an active virtual environment, run

```sh
python -m pip install -r requirements-dev.txt
python -m pytest -q
```

## Try the boundary case

```python
from decimal import Decimal
from shipping import quote

print(quote(Decimal("49.995")))
# Quote(shipping=Decimal('0.00'), reason='FREE_STANDARD')
```
