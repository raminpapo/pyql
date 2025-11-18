# Documentation: test_currrencies.py

## File Metadata

- **Path:** `test/test_currrencies.py`
- **Size:** 483 bytes (20 lines)
- **Language:** python
- **Extension:** `.py`

## Overview

This is a python source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 2
- Lines of code: 20

## Source Code

```python
import unittest

from quantlib.currency.api import Currency, USDCurrency

class TestCurrency(unittest.TestCase):

    def test_create_currency(self):
        currency = Currency()
        self.assertEqual('null currency', str(currency))

    def test_from_name(self):
        cu_1 = Currency.from_name('USD')
        cu_2 = USDCurrency()
        self.assertEqual(cu_1.name, cu_2.name)
        self.assertIsInstance(cu_1, USDCurrency)

if __name__ == '__main__':
    unittest.main()


```

## Detailed Analysis

### Classes Defined

- `TestCurrency`

### Functions/Methods

- `test_create_currency()`
- `test_from_name()`

## Keywords Extracted

4 keywords identified (see `test_currrencies.py_kw.md`)

## Related Files

**Imported modules:**

- `Currency`
- `quantlib.currency.api`
- `unittest`

---
*Generated: 2025-11-18 08:04:21*
