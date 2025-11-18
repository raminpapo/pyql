# Documentation: test_cashflows.py

## File Metadata

- **Path:** `test/test_cashflows.py`
- **Size:** 751 bytes (31 lines)
- **Language:** python
- **Extension:** `.py`

## Overview

This is a python source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 2
- Lines of code: 31

## Source Code

```python
import unittest

from quantlib.time.date import Date
import quantlib.cashflow as cf
from datetime import date


class TestQuantLibDate(unittest.TestCase):

    def test_simple_cashflow(self):

        cf_date = Date(1, 7, 2030)
        cf_amount = 100.0

        test_cf = cf.SimpleCashFlow(cf_amount, cf_date)

        self.assertEqual(test_cf.amount, cf_amount)
        self.assertEqual(test_cf.date, cf_date)

    def test_leg(self):

        cf_date = Date(1, 7, 2030)
        pydate = date(2030, 7, 1)
        cf_amount = 100.0

        leg = [cf.SimpleCashFlow(cf_amount, cf_date),]

        test_leg = cf.Leg(leg)
        self.assertEqual(len(test_leg), 1)
        self.assertEqual([(cf.amount, cf.date) for cf in test_leg], [(100.0, pydate)])

```

## Detailed Analysis

### Classes Defined

- `TestQuantLibDate`

### Functions/Methods

- `test_simple_cashflow()`
- `test_leg()`

## Keywords Extracted

3 keywords identified (see `test_cashflows.py_kw.md`)

## Related Files

**Imported modules:**

- `Date`
- `date`
- `datetime`
- `quantlib.cashflow`
- `quantlib.time.date`
- `unittest`

---
*Generated: 2025-11-18 08:04:21*
