# Documentation: _heston_black_vol_surface.pxd

## File Metadata

- **Path:** `quantlib/termstructures/volatility/equityfx/_heston_black_vol_surface.pxd`
- **Size:** 751 bytes (12 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 2
- Lines of code: 12

## Source Code

```cython
from ._black_vol_term_structure cimport BlackVolTermStructure
from quantlib.pricingengines.vanilla._analytic_heston_engine cimport AnalyticHestonEngine
from quantlib.handle cimport Handle
from quantlib.models.equity._heston_model cimport HestonModel

cdef extern from 'ql/termstructures/volatility/equityfx/hestonblackvolsurface.hpp' namespace 'QuantLib' nogil:

    cdef cppclass HestonBlackVolSurface(BlackVolTermStructure):
        HestonBlackVolSurface(const Handle[HestonModel]& hestonModel,
                              AnalyticHestonEngine.ComplexLogFormula cplxLogFormula, # = AnalyticHestonEngine::Gatheral
                              AnalyticHestonEngine.Integration integration) # = AnalyticHestonEngine::Integration::gaussLaguerre(164)

```

## Detailed Analysis

### Classes Defined

- `HestonBlackVolSurface`

## Keywords Extracted

3 keywords identified (see `_heston_black_vol_surface.pxd_kw.md`)

## Related Files

**Imported modules:**

- `._black_vol_term_structure`
- `AnalyticHestonEngine`
- `BlackVolTermStructure`
- `Handle`
- `HestonModel`
- `quantlib.handle`
- `quantlib.models.equity._heston_model`
- `quantlib.pricingengines.vanilla._analytic_heston_engine`

---
*Generated: 2025-11-18 08:04:21*
