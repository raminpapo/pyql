# Documentation: cashflow.pxd

## File Metadata

- **Path:** `quantlib/cashflow.pxd`
- **Size:** 305 bytes (16 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 3
- Functions/Methods: 6
- Lines of code: 16

## Source Code

```cython
cimport quantlib._cashflow as _cf

from quantlib.handle cimport shared_ptr
from libcpp.vector cimport vector

cdef class CashFlow:
    cdef shared_ptr[_cf.CashFlow] _thisptr

cdef class SimpleCashFlow(CashFlow):
    pass

cdef class Leg:
    cdef _cf.Leg _thisptr

cdef list leg_items(const _cf.Leg& leg)

```

## Detailed Analysis

### Classes Defined

- `CashFlow`
- `SimpleCashFlow`
- `Leg`

## Keywords Extracted

7 keywords identified (see `cashflow.pxd_kw.md`)

## Related Files

**Imported modules:**

- `libcpp.vector`
- `quantlib._cashflow`
- `quantlib.handle`
- `shared_ptr`
- `vector`

---
*Generated: 2025-11-18 08:04:21*
