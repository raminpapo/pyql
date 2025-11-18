# Documentation: swap.pxd

## File Metadata

- **Path:** `quantlib/instruments/swap.pxd`
- **Size:** 212 bytes (10 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 2
- Functions/Methods: 3
- Lines of code: 10

## Source Code

```cython
from ..instrument cimport Instrument

cdef extern from "ql/instruments/swap.hpp" namespace "QuantLib::Swap" nogil:
    cpdef enum class Type:
        Receiver
        Payer

cdef class Swap(Instrument):
    pass

```

## Detailed Analysis

### Classes Defined

- `Type`
- `Swap`

## Keywords Extracted

5 keywords identified (see `swap.pxd_kw.md`)

## Related Files

**Imported modules:**

- `..instrument`
- `Instrument`

---
*Generated: 2025-11-18 08:04:21*
