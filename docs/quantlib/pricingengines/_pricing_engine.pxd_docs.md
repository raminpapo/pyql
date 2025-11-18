# Documentation: _pricing_engine.pxd

## File Metadata

- **Path:** `quantlib/pricingengines/_pricing_engine.pxd`
- **Size:** 115 bytes (5 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 2
- Lines of code: 5

## Source Code

```cython
cdef extern from 'ql/pricingengine.hpp' namespace 'QuantLib' nogil:

    cdef cppclass PricingEngine:
        pass

```

## Detailed Analysis

### Classes Defined

- `PricingEngine`

## Keywords Extracted

3 keywords identified (see `_pricing_engine.pxd_kw.md`)

## Related Files

*(No explicit imports/includes found)*

---
*Generated: 2025-11-18 08:04:21*
