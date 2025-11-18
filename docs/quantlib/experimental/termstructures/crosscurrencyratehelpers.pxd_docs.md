# Documentation: crosscurrencyratehelpers.pxd

## File Metadata

- **Path:** `quantlib/experimental/termstructures/crosscurrencyratehelpers.pxd`
- **Size:** 254 bytes (8 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 2
- Functions/Methods: 2
- Lines of code: 8

## Source Code

```cython
from quantlib.termstructures.yields.rate_helpers cimport RelativeDateRateHelper

cdef class ConstNotionalCrossCurrencyBasisSwapRateHelper(RelativeDateRateHelper):
    pass

cdef class MtMCrossCurrencyBasisSwapRateHelper(RelativeDateRateHelper):
    pass

```

## Detailed Analysis

### Classes Defined

- `ConstNotionalCrossCurrencyBasisSwapRateHelper`
- `MtMCrossCurrencyBasisSwapRateHelper`

## Keywords Extracted

3 keywords identified (see `crosscurrencyratehelpers.pxd_kw.md`)

## Related Files

**Imported modules:**

- `RelativeDateRateHelper`
- `quantlib.termstructures.yields.rate_helpers`

---
*Generated: 2025-11-18 08:04:21*
