# Documentation: swaption.pxd

## File Metadata

- **Path:** `quantlib/instruments/swaption.pxd`
- **Size:** 481 bytes (17 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 3
- Functions/Methods: 5
- Lines of code: 17

## Source Code

```cython
from . cimport _swaption
from ..option cimport Option

cdef extern from "ql/instruments/swaption.hpp" namespace "QuantLib::Settlement":
    cpdef enum class Method "QuantLib::Settlement::Method":
        PhysicalOTC
        PhysicalCleared
        CollateralizedCashPrice
        ParYieldCurve

    cpdef enum class Type "QuantLib::Settlement::Type":
        Physical
        Cash

cdef class Swaption(Option):
    cdef inline _swaption.Swaption* get_swaption(self) noexcept nogil

```

## Detailed Analysis

### Classes Defined

- `Swaption`

## Keywords Extracted

7 keywords identified (see `swaption.pxd_kw.md`)

## Related Files

**Imported modules:**

- `.`
- `..option`
- `Option`
- `_swaption`

---
*Generated: 2025-11-18 08:04:21*
