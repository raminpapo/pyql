# Documentation: test_region.py

## File Metadata

- **Path:** `test/test_region.py`
- **Size:** 776 bytes (29 lines)
- **Language:** python
- **Extension:** `.py`

## Overview

"""
 Copyright (C) 2016, Enthought Inc
 Copyright (C) 2016, Patrick Henaff

 This program is distributed in the hope that it will be useful, but WITHOUT
 ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS
 FOR A PARTICULAR PURPOSE.  See the license for more details.
"""

**Code Statistics:**
- Classes: 1
- Functions/Methods: 2
- Lines of code: 29

## Source Code

```python
"""
 Copyright (C) 2016, Enthought Inc
 Copyright (C) 2016, Patrick Henaff

 This program is distributed in the hope that it will be useful, but WITHOUT
 ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS
 FOR A PARTICULAR PURPOSE.  See the license for more details.
"""

import unittest

from quantlib.indexes.api import Region, CustomRegion, USRegion


class TestRegion(unittest.TestCase):

    def test_custom_region(self):
        re = CustomRegion('Africa', 'AF')
        self.assertEqual(re.name, 'Africa')

    def test_from_name(self):
        re_1 = Region.from_name('US')
        re_2 = USRegion()
        self.assertEqual(re_1.name, re_2.name)
        self.assertIsInstance(re_1, USRegion)

if __name__ == '__main__':
    unittest.main()

```

## Detailed Analysis

### Classes Defined

- `TestRegion`

### Functions/Methods

- `test_custom_region()`
- `test_from_name()`

## Keywords Extracted

11 keywords identified (see `test_region.py_kw.md`)

## Related Files

**Imported modules:**

- `Region`
- `quantlib.indexes.api`
- `unittest`

---
*Generated: 2025-11-18 08:04:21*
