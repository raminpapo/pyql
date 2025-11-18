# Documentation: interest_rate.pxd

## File Metadata

- **Path:** `quantlib/interest_rate.pxd`
- **Size:** 138 bytes (6 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 2
- Lines of code: 6

## Source Code

```cython
from quantlib.handle cimport shared_ptr
from . cimport _interest_rate as _ir

cdef class InterestRate:
    cdef _ir.InterestRate _thisptr

```

## Detailed Analysis

### Classes Defined

- `InterestRate`

## Keywords Extracted

3 keywords identified (see `interest_rate.pxd_kw.md`)

## Related Files

**Imported modules:**

- `.`
- `_interest_rate`
- `quantlib.handle`
- `shared_ptr`

---
*Generated: 2025-11-18 08:04:21*
