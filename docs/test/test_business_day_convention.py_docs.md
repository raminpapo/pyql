# Documentation: test_business_day_convention.py

## File Metadata

- **Path:** `test/test_business_day_convention.py`
- **Size:** 516 bytes (24 lines)
- **Language:** python
- **Extension:** `.py`

## Overview

This is a python source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 1
- Lines of code: 24

## Source Code

```python
import unittest

from quantlib.time.businessdayconvention import (
    Following, Preceding)

from quantlib.time.businessdayconvention import BusinessDayConvention


class TestBusinessDayConvention(unittest.TestCase):

    def test_creation(self):

        b = BusinessDayConvention['Following']

        self.assertEqual(b.name, 'Following')
        self.assertEqual(b, Following)

        c = BusinessDayConvention(Preceding)
        self.assertEqual(c, Preceding)


if __name__ == '__main__':
    unittest.main()

```

## Detailed Analysis

### Classes Defined

- `TestBusinessDayConvention`

### Functions/Methods

- `test_creation()`

## Keywords Extracted

2 keywords identified (see `test_business_day_convention.py_kw.md`)

## Related Files

**Imported modules:**

- `BusinessDayConvention`
- `quantlib.time.businessdayconvention`
- `unittest`

---
*Generated: 2025-11-18 08:04:21*
