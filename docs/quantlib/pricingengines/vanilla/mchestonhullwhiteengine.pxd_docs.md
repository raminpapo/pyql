# Documentation: mchestonhullwhiteengine.pxd

## File Metadata

- **Path:** `quantlib/pricingengines/vanilla/mchestonhullwhiteengine.pxd`
- **Size:** 109 bytes (5 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 1
- Lines of code: 5

## Source Code

```cython
from .mcvanillaengine cimport MCVanillaEngine

cdef class MCHestonHullWhiteEngine(MCVanillaEngine):
    pass

```

## Detailed Analysis

### Classes Defined

- `MCHestonHullWhiteEngine`

## Keywords Extracted

2 keywords identified (see `mchestonhullwhiteengine.pxd_kw.md`)

## Related Files

**Imported modules:**

- `.mcvanillaengine`
- `MCVanillaEngine`

---
*Generated: 2025-11-18 08:04:21*
