# Documentation: currencies.pxd

## File Metadata

- **Path:** `quantlib/currency/currencies.pxd`
- **Size:** 692 bytes (47 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 15
- Functions/Methods: 15
- Lines of code: 47

## Source Code

```cython
from .currency cimport Currency

cdef class USDCurrency(Currency):
    pass

cdef class EURCurrency(Currency):
    pass

cdef class GBPCurrency(Currency):
    pass

cdef class JPYCurrency(Currency):
    pass

cdef class CHFCurrency(Currency):
    pass

cdef class AUDCurrency(Currency):
    pass

cdef class DKKCurrency(Currency):
    pass

cdef class INRCurrency(Currency):
    pass

cdef class HKDCurrency(Currency):
    pass

cdef class NOKCurrency(Currency):
    pass

cdef class NZDCurrency(Currency):
    pass

cdef class PLNCurrency(Currency):
    pass

cdef class SEKCurrency(Currency):
    pass

cdef class SGDCurrency(Currency):
    pass

cdef class ZARCurrency(Currency):
    pass

```

## Detailed Analysis

### Classes Defined

- `USDCurrency`
- `EURCurrency`
- `GBPCurrency`
- `JPYCurrency`
- `CHFCurrency`
- `AUDCurrency`
- `DKKCurrency`
- `INRCurrency`
- `HKDCurrency`
- `NOKCurrency`
- `NZDCurrency`
- `PLNCurrency`
- `SEKCurrency`
- `SGDCurrency`
- `ZARCurrency`

## Keywords Extracted

16 keywords identified (see `currencies.pxd_kw.md`)

## Related Files

**Imported modules:**

- `.currency`
- `Currency`

---
*Generated: 2025-11-18 08:04:21*
