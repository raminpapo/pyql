# Documentation: _g2_swaption_engine.pxd

## File Metadata

- **Path:** `quantlib/pricingengines/swaption/_g2_swaption_engine.pxd`
- **Size:** 466 bytes (13 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 2
- Lines of code: 13

## Source Code

```cython
from quantlib.types cimport Real Size
from quantlib.handle cimport shared_ptr
from quantlib.models.shortrate.twofactormodels._g2 cimport G2
from quantlib.pricingengines._pricingengine cimport PricingEngine

cdef extern from 'ql/pricingengines/swaption/g2swaptionengine.hpp' namespace 'QuantLib' nogil:

    cdef cppclass G2SwaptionEngine(PricingEngine):
        G2SwaptionEngine(
            shared_ptr[G2]& model,
            Real range
            Size intervals)

```

## Detailed Analysis

### Classes Defined

- `G2SwaptionEngine`

## Keywords Extracted

3 keywords identified (see `_g2_swaption_engine.pxd_kw.md`)

## Related Files

**Imported modules:**

- `G2`
- `PricingEngine`
- `Real`
- `quantlib.handle`
- `quantlib.models.shortrate.twofactormodels._g2`
- `quantlib.pricingengines._pricingengine`
- `quantlib.types`
- `shared_ptr`

---
*Generated: 2025-11-18 08:04:21*
