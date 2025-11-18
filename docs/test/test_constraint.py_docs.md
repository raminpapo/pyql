# Documentation: test_constraint.py

## File Metadata

- **Path:** `test/test_constraint.py`
- **Size:** 503 bytes (24 lines)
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

from quantlib.math.hestonhwcorrelationconstraint import (
    HestonHullWhiteCorrelationConstraint)

from quantlib.math.array import qlarray_from_pyarray


class TestConstraint(unittest.TestCase):

    def test_1(self):
        c = HestonHullWhiteCorrelationConstraint(-0.5)

        # Heston parameter p[3] is correlation

        p = qlarray_from_pyarray([1, 1, 1, 0.5, 1])

        res = c.test(p)

        self.assertEqual(res, True)

if __name__ == '__main__':
    unittest.main()

```

## Detailed Analysis

### Classes Defined

- `TestConstraint`

### Functions/Methods

- `test_1()`

## Keywords Extracted

2 keywords identified (see `test_constraint.py_kw.md`)

## Related Files

**Imported modules:**

- `qlarray_from_pyarray`
- `quantlib.math.array`
- `quantlib.math.hestonhwcorrelationconstraint`
- `unittest`

---
*Generated: 2025-11-18 08:04:21*
