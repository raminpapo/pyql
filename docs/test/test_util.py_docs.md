# Documentation: test_util.py

## File Metadata

- **Path:** `test/test_util.py`
- **Size:** 1,066 bytes (41 lines)
- **Language:** python
- **Extension:** `.py`

## Overview

This is a python source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 3
- Lines of code: 41

## Source Code

```python
import datetime

import unittest
from quantlib.time.date import Date, Nov, today

from quantlib.util.converter import pydate_to_qldate


class TestUtil(unittest.TestCase):

    def test_converter_1(self):
        ql_today_1 = today()
        py_today = datetime.date.today()
        ql_today_2 = pydate_to_qldate(py_today)

        self.assertEqual(ql_today_1.day, ql_today_2.day)
        self.assertEqual(ql_today_1.month, ql_today_2.month)
        self.assertEqual(ql_today_1.year, ql_today_2.year)

    def test_converter_2(self):

        ql_1 = Date(20, Nov, 2005)
        ql_2 = pydate_to_qldate('20-Nov-2005')

        self.assertEqual(ql_1.day, ql_2.day)
        self.assertEqual(ql_1.month, ql_2.month)
        self.assertEqual(ql_1.year, ql_2.year)

    def test_converter_2(self):

        ql_1 = Date(20, Nov, 2005)
        ql_2 = pydate_to_qldate('20-Nov-2005')

        self.assertEqual(ql_1.day, ql_2.day)
        self.assertEqual(ql_1.month, ql_2.month)
        self.assertEqual(ql_1.year, ql_2.year)

if __name__ == '__main__':
    unittest.main()


```

## Detailed Analysis

### Classes Defined

- `TestUtil`

### Functions/Methods

- `test_converter_1()`
- `test_converter_2()`
- `test_converter_2()`

## Keywords Extracted

3 keywords identified (see `test_util.py_kw.md`)

## Related Files

**Imported modules:**

- `Date`
- `datetime`
- `pydate_to_qldate`
- `quantlib.time.date`
- `quantlib.util.converter`
- `unittest`

---
*Generated: 2025-11-18 08:04:21*
