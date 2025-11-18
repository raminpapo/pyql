# Documentation: vanilla.pxd

## File Metadata

- **Path:** `quantlib/pricingengines/vanilla/vanilla.pxd`
- **Size:** 891 bytes (36 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 10
- Functions/Methods: 11
- Lines of code: 36

## Source Code

```cython
from quantlib.pricingengines.engine cimport PricingEngine

from quantlib.processes.black_scholes_process cimport GeneralizedBlackScholesProcess

from .analytic_heston_engine cimport AnalyticHestonEngine

cdef class VanillaOptionEngine(PricingEngine):
    cdef GeneralizedBlackScholesProcess process

cdef class AnalyticEuropeanEngine(VanillaOptionEngine):
    pass

cdef class BaroneAdesiWhaleyApproximationEngine(VanillaOptionEngine):
    pass

cdef class AnalyticBSMHullWhiteEngine(PricingEngine):
    pass

cdef class AnalyticHestonHullWhiteEngine(PricingEngine):
    pass

cdef class FdHestonHullWhiteVanillaEngine(PricingEngine):
    pass

cdef class BatesEngine(AnalyticHestonEngine):
    pass

cdef class BatesDetJumpEngine(BatesEngine):
    pass

cdef class BatesDoubleExpEngine(AnalyticHestonEngine):
    pass

cdef class BatesDoubleExpDetJumpEngine(BatesDoubleExpEngine):
    pass

```

## Detailed Analysis

### Classes Defined

- `VanillaOptionEngine`
- `AnalyticEuropeanEngine`
- `BaroneAdesiWhaleyApproximationEngine`
- `AnalyticBSMHullWhiteEngine`
- `AnalyticHestonHullWhiteEngine`
- `FdHestonHullWhiteVanillaEngine`
- `BatesEngine`
- `BatesDetJumpEngine`
- `BatesDoubleExpEngine`
- `BatesDoubleExpDetJumpEngine`

## Keywords Extracted

12 keywords identified (see `vanilla.pxd_kw.md`)

## Related Files

**Imported modules:**

- `.analytic_heston_engine`
- `AnalyticHestonEngine`
- `GeneralizedBlackScholesProcess`
- `PricingEngine`
- `quantlib.pricingengines.engine`
- `quantlib.processes.black_scholes_process`

---
*Generated: 2025-11-18 08:04:21*
