# Documentation: credit_default_swap.pxd

## File Metadata

- **Path:** `quantlib/instruments/credit_default_swap.pxd`
- **Size:** 252 bytes (10 lines)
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

cdef extern from 'ql/instruments/creditdefaultswap.hpp' namespace 'QuantLib::CreditDefaultSwap':
    cpdef enum class PricingModel:
        Midpoint
        ISDA

cdef class CreditDefaultSwap(Instrument):
    pass

```

## Detailed Analysis

### Classes Defined

- `PricingModel`
- `CreditDefaultSwap`

## Keywords Extracted

6 keywords identified (see `credit_default_swap.pxd_kw.md`)

## Related Files

**Imported modules:**

- `..instrument`
- `Instrument`

---
*Generated: 2025-11-18 08:04:21*
