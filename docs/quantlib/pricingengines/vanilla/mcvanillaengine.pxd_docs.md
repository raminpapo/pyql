# Documentation: mcvanillaengine.pxd

## File Metadata

- **Path:** `quantlib/pricingengines/vanilla/mcvanillaengine.pxd`
- **Size:** 278 bytes (14 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 3
- Lines of code: 14

## Source Code

```cython
cimport quantlib.pricingengines._pricing_engine as _pe
from quantlib.pricingengines.engine cimport PricingEngine

cdef enum RngTrait:
    PseudoRandom
    LowDiscrepance

cdef enum MCTrait:
    MultiVariate
    SingleVariate

cdef class MCVanillaEngine(PricingEngine):
    pass

```

## Detailed Analysis

### Classes Defined

- `MCVanillaEngine`

## Keywords Extracted

3 keywords identified (see `mcvanillaengine.pxd_kw.md`)

## Related Files

**Imported modules:**

- `PricingEngine`
- `quantlib.pricingengines._pricing_engine`
- `quantlib.pricingengines.engine`

---
*Generated: 2025-11-18 08:04:21*
