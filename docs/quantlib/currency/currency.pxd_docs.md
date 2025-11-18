# Documentation: currency.pxd

## File Metadata

- **Path:** `quantlib/currency/currency.pxd`
- **Size:** 386 bytes (14 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 2
- Lines of code: 14

## Source Code

```cython
#
# Copyright (C) 2011, Enthought Inc
# Copyright (C) 2011, Patrick Henaff
#
# This program is distributed in the hope that it will be useful, but WITHOUT
# ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS
# FOR A PARTICULAR PURPOSE.  See the license for more details.
#

from . cimport _currency

cdef class Currency:
    cdef _currency.Currency *_thisptr

```

## Detailed Analysis

### Classes Defined

- `Currency`

## Keywords Extracted

11 keywords identified (see `currency.pxd_kw.md`)

## Related Files

**Imported modules:**

- `.`
- `_currency`

---
*Generated: 2025-11-18 08:04:21*
