# Documentation: test_bond_helpers.py

## File Metadata

- **Path:** `test/test_bond_helpers.py`
- **Size:** 1,217 bytes (48 lines)
- **Language:** python
- **Extension:** `.py`

## Overview

This is a python source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 1
- Lines of code: 48

## Source Code

```python
import unittest

from quantlib.quotes import SimpleQuote
from quantlib.termstructures.yields.bond_helpers import (
    FixedRateBondHelper)
from quantlib.time.api import (
    Annual, DateGeneration, Date, DayCounter, ModifiedFollowing, Following, Period, Schedule, TARGET)

class TestFixedRateBondHelper(unittest.TestCase):

    def test_create_fixed_rate_bond_helper(self):

        issue_date = Date(20, 3, 2014)
        maturity = Date(20, 3, 2019)

        schedule = Schedule(
            issue_date,
            maturity,
            Period(Annual),
            TARGET(),
            ModifiedFollowing,
            ModifiedFollowing,
            DateGeneration.Backward,
            False
        )

        clean_price = 71.23
        settlement_days = 3
        rates = [0.035]

        daycounter = DayCounter.from_name("Actual/Actual (Bond)")
        helper = FixedRateBondHelper(
            SimpleQuote(clean_price),
            settlement_days,
            100.0,
            schedule,
            rates,
            daycounter,
            Following,
            100.0,
            issue_date)

        self.assertEqual(helper.quote.value, clean_price)


if __name__ == '__main__':
    unittest.main()

```

## Detailed Analysis

### Classes Defined

- `TestFixedRateBondHelper`

### Functions/Methods

- `test_create_fixed_rate_bond_helper()`

## Keywords Extracted

3 keywords identified (see `test_bond_helpers.py_kw.md`)

## Related Files

**Imported modules:**

- `SimpleQuote`
- `quantlib.quotes`
- `quantlib.termstructures.yields.bond_helpers`
- `quantlib.time.api`
- `unittest`

---
*Generated: 2025-11-18 08:04:21*
