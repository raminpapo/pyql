# Documentation: payoffs.pxd

## File Metadata

- **Path:** `quantlib/payoffs.pxd`
- **Size:** 302 bytes (15 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 4
- Functions/Methods: 5
- Lines of code: 15

## Source Code

```cython
from quantlib.handle cimport shared_ptr
from . cimport _payoffs

cdef class Payoff:
    cdef shared_ptr[_payoffs.Payoff] _thisptr

cdef class StrikedTypePayoff(Payoff):
    pass

cdef class PlainVanillaPayoff(StrikedTypePayoff):
    pass

cdef class PercentageStrikePayoff(StrikedTypePayoff):
    pass

```

## Detailed Analysis

### Classes Defined

- `Payoff`
- `StrikedTypePayoff`
- `PlainVanillaPayoff`
- `PercentageStrikePayoff`

## Keywords Extracted

6 keywords identified (see `payoffs.pxd_kw.md`)

## Related Files

**Imported modules:**

- `.`
- `_payoffs`
- `quantlib.handle`
- `shared_ptr`

---
*Generated: 2025-11-18 08:04:21*
