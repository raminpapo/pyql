# Documentation: _fdg2_swaption_engine.pxd

## File Metadata

- **Path:** `quantlib/pricingengines/swaption/_fdg2_swaption_engine.pxd`
- **Size:** 784 bytes (20 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 2
- Lines of code: 20

## Source Code

```cython
from quantlib.types cimport Real Size
from quantlib.handle cimport shared_ptr
from quantlib.models.shortrate.twofactormodels._g2 cimport G2
from quantlib.pricingengines._pricingengine cimport PricingEngine
from quantlib.mdethods.finitedifferences.solvers._fdmbackwardsolver cimport FdmSchemeDesc

cdef extern from 'ql/pricingengines/swaption/fdg2swaptionengine.hpp' namespace 'QuantLib' nogil:

    cdef cppclass FdG2SwaptionEngine(PricingEngine):
        FdG2SwaptionEngine(
            shared_ptr[G2]& model,
            Size tGrid, # = 100
            Size xGrid, # = 50,
            Size yGrid, # = 50,
            SIze dampingSteps, # = 0
            Real invEps, # = 1e-5
            const FdmSchemeDesc& schemeDesc) # =FdmSchemeDesc::Hundsdorfer()

            Size intervals)

```

## Detailed Analysis

### Classes Defined

- `FdG2SwaptionEngine`

## Keywords Extracted

3 keywords identified (see `_fdg2_swaption_engine.pxd_kw.md`)

## Related Files

**Imported modules:**

- `FdmSchemeDesc`
- `G2`
- `PricingEngine`
- `Real`
- `quantlib.handle`
- `quantlib.mdethods.finitedifferences.solvers._fdmbackwardsolver`
- `quantlib.models.shortrate.twofactormodels._g2`
- `quantlib.pricingengines._pricingengine`
- `quantlib.types`
- `shared_ptr`

---
*Generated: 2025-11-18 08:04:21*
