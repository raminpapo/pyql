# Documentation: heston_black_vol_surface.pyx

## File Metadata

- **Path:** `quantlib/termstructures/volatility/equityfx/heston_black_vol_surface.pyx`
- **Size:** 728 bytes (11 lines)
- **Language:** cython
- **Extension:** `.pyx`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 2
- Lines of code: 11

## Source Code

```cython
from cython.operator cimport dereference as deref
from quantlib.handle cimport Handle
from quantlib.pricingengines.vanilla.analytic_heston_engine cimport ComplexLogFormula, Integration
from quantlib.models.equity.heston_model cimport HestonModel
cimport quantlib.models.equity._heston_model as _hm
from . cimport _heston_black_vol_surface as _hbvs

cdef class HestonBlackVolSurface(BlackVolTermStructure):
    def __init__(self, HestonModel heston_model, ComplexLogFormula cplx_log_formula=ComplexLogFormula.Gatheral, Integration integration = Integration.gaussLaguerre(164)):
        self._thisptr.reset(new _hbvs.HestonBlackVolSurface(Handle[_hm.HestonModel](heston_model._thisptr), cplx_log_formula, deref(integration.itg)))

```

## Detailed Analysis

### Classes Defined

- `HestonBlackVolSurface`

### Functions/Methods

- `__init__()`

## Keywords Extracted

3 keywords identified (see `heston_black_vol_surface.pyx_kw.md`)

## Related Files

**Imported modules:**

- `.`
- `ComplexLogFormula`
- `Handle`
- `HestonModel`
- `_heston_black_vol_surface`
- `cython.operator`
- `dereference`
- `quantlib.handle`
- `quantlib.models.equity._heston_model`
- `quantlib.models.equity.heston_model`
- `quantlib.pricingengines.vanilla.analytic_heston_engine`

---
*Generated: 2025-11-18 08:04:21*
