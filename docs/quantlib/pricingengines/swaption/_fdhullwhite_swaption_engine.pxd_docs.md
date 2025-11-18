# Documentation: _fdhullwhite_swaption_engine.pxd

## File Metadata

- **Path:** `quantlib/pricingengines/swaption/_fdhullwhite_swaption_engine.pxd`
- **Size:** 762 bytes (17 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 2
- Lines of code: 17

## Source Code

```cython
from quantlib.types cimport Real, Size
from quantlib.handle cimport shared_ptr
from quantlib.pricingengines._pricing_engine cimport PricingEngine
from quantlib.models.shortrate.onefactormodels._hullwhite cimport HullWhite
from quantlib.methods.finitedifferences.solvers._fdmbackwardsolver cimport FdmSchemeDesc

cdef extern from 'ql/pricingengines/swaption/fdhullwhiteswaptionengine.hpp' namespace 'QuantLib' nogil:

    cdef cppclass FdHullWhiteSwaptionEngine(PricingEngine):
        FdHullWhiteSwaptionEngine(
            shared_ptr[HullWhite]& model,
            Size tGrid, # = 100
            Size xGrid, # = 100
            Size dampingSteps, # = 0
            Real invEps, # = 1e-5
            const FdmSchemeDesc& schemeDesc) # =FdmSchemeDesc::Douglas()

```

## Detailed Analysis

### Classes Defined

- `FdHullWhiteSwaptionEngine`

## Keywords Extracted

3 keywords identified (see `_fdhullwhite_swaption_engine.pxd_kw.md`)

## Related Files

**Imported modules:**

- `FdmSchemeDesc`
- `HullWhite`
- `PricingEngine`
- `Real`
- `quantlib.handle`
- `quantlib.methods.finitedifferences.solvers._fdmbackwardsolver`
- `quantlib.models.shortrate.onefactormodels._hullwhite`
- `quantlib.pricingengines._pricing_engine`
- `quantlib.types`
- `shared_ptr`

---
*Generated: 2025-11-18 08:04:21*
