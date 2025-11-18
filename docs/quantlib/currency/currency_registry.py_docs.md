# Documentation: currency_registry.py

## File Metadata

- **Path:** `quantlib/currency/currency_registry.py`
- **Size:** 856 bytes (26 lines)
- **Language:** python
- **Extension:** `.py`

## Overview

This is a python source file.

**Code Statistics:**
- Classes: 0
- Functions/Methods: 1
- Lines of code: 26

## Source Code

```python
from quantlib.currency.currencies import (
    USDCurrency, EURCurrency, GBPCurrency, JPYCurrency, CHFCurrency,
    AUDCurrency, DKKCurrency, INRCurrency, HKDCurrency, NOKCurrency,
    NZDCurrency, PLNCurrency, SEKCurrency, SGDCurrency, ZARCurrency
)
from quantlib.util.object_registry import ObjectRegistry

REGISTERED_CURRENCY = [
    USDCurrency, EURCurrency, GBPCurrency, JPYCurrency, CHFCurrency,
    AUDCurrency, DKKCurrency, INRCurrency, HKDCurrency, NOKCurrency,
    NZDCurrency, PLNCurrency, SEKCurrency, SGDCurrency, ZARCurrency
]

def initialize_currency_registry():

    registry = ObjectRegistry('Currency')

    for currency_cls in REGISTERED_CURRENCY:
        currency = currency_cls()
        registry.register(currency.code, currency)

    return registry

REGISTRY = initialize_currency_registry()
currency_from_name = REGISTRY.from_name

```

## Detailed Analysis


### Functions/Methods

- `initialize_currency_registry()`

## Keywords Extracted

3 keywords identified (see `currency_registry.py_kw.md`)

## Related Files

**Imported modules:**

- `ObjectRegistry`
- `quantlib.currency.currencies`
- `quantlib.util.object_registry`

---
*Generated: 2025-11-18 08:04:21*
