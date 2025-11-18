# Documentation: fdblackscholesvanillaengine.pxd

## File Metadata

- **Path:** `quantlib/pricingengines/vanilla/fdblackscholesvanillaengine.pxd`
- **Size:** 259 bytes (10 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 2
- Lines of code: 10

## Source Code

```cython
from quantlib.pricingengines.engine cimport PricingEngine
from . cimport _fdblackscholesvanillaengine as _fdbs

cdef class FdBlackScholesVanillaEngine(PricingEngine):
    pass

cpdef enum CashDividendModel:
    Spot = _fdbs.Spot
    Escrowed = _fdbs.Escrowed

```

## Detailed Analysis

### Classes Defined

- `FdBlackScholesVanillaEngine`

## Keywords Extracted

3 keywords identified (see `fdblackscholesvanillaengine.pxd_kw.md`)

## Related Files

**Imported modules:**

- `.`
- `PricingEngine`
- `_fdblackscholesvanillaengine`
- `quantlib.pricingengines.engine`

---
*Generated: 2025-11-18 08:04:21*
