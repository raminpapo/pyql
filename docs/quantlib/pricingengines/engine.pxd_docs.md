# Documentation: engine.pxd

## File Metadata

- **Path:** `quantlib/pricingengines/engine.pxd`
- **Size:** 170 bytes (6 lines)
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
cimport quantlib.pricingengines._pricing_engine as _pe

cdef class PricingEngine:
    cdef shared_ptr[_pe.PricingEngine] _thisptr

```

## Detailed Analysis

### Classes Defined

- `PricingEngine`

## Keywords Extracted

3 keywords identified (see `engine.pxd_kw.md`)

## Related Files

**Imported modules:**

- `quantlib.handle`
- `quantlib.pricingengines._pricing_engine`
- `shared_ptr`

---
*Generated: 2025-11-18 08:04:21*
