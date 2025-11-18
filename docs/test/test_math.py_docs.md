# Documentation: test_math.py

## File Metadata

- **Path:** `test/test_math.py`
- **Size:** 716 bytes (35 lines)
- **Language:** python
- **Extension:** `.py`

## Overview

This is a python source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 4
- Lines of code: 35

## Source Code

```python
import unittest

from quantlib.math.array import Array, qlarray_from_pyarray


class TestMath(unittest.TestCase):

    def test_array_1(self):
        v = 3.14
        x = Array(10, v)

        self.assertEqual(x[4], v)
        self.assertEqual(len(x), 10)

    def test_array_2(self):
        v = 3.14
        x = Array(10, v)
        x[4] = 2*v
        self.assertEqual(x[4], 2*v)

    def test_array_out_of_bounds(self):
        v = 3.14
        x = Array(10, v)
        with self.assertRaises(IndexError):
            x[12] = 2*v

    def test_array_conversion(self):
        p = [1,2,3,4]
        x = qlarray_from_pyarray(p)
        self.assertEqual(x[2], p[2])


if __name__ == '__main__':
    unittest.main()

```

## Detailed Analysis

### Classes Defined

- `TestMath`

### Functions/Methods

- `test_array_1()`
- `test_array_2()`
- `test_array_out_of_bounds()`
- `test_array_conversion()`

## Keywords Extracted

5 keywords identified (see `test_math.py_kw.md`)

## Related Files

**Imported modules:**

- `Array`
- `quantlib.math.array`
- `unittest`

---
*Generated: 2025-11-18 08:04:21*
