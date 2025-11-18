# Documentation: _jamshidian_swaption_engine.pxd

## File Metadata

- **Path:** `quantlib/pricingengines/swaption/_jamshidian_swaption_engine.pxd`
- **Size:** 568 bytes (13 lines)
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
from quantlib.handle cimport shared_ptr, Handle
from quantlib.termstructures._yield_term_structure cimport YieldTermStructure
from quantlib.pricingengines._pricing_engine cimport PricingEngine
cimport quantlib.models.shortrate._onefactor_model as _ofm


cdef extern from 'ql/pricingengines/swaption/jamshidianswaptionengine.hpp' namespace 'QuantLib' nogil:

    cdef cppclass JamshidianSwaptionEngine(PricingEngine):
        JamshidianSwaptionEngine(
              shared_ptr[_ofm.OneFactorAffineModel]& model,
              Handle[YieldTermStructure]& termStructure)

```

## Detailed Analysis

### Classes Defined

- `JamshidianSwaptionEngine`

## Keywords Extracted

3 keywords identified (see `_jamshidian_swaption_engine.pxd_kw.md`)

## Related Files

**Imported modules:**

- `PricingEngine`
- `YieldTermStructure`
- `quantlib.handle`
- `quantlib.models.shortrate._onefactor_model`
- `quantlib.pricingengines._pricing_engine`
- `quantlib.termstructures._yield_term_structure`
- `shared_ptr`

---
*Generated: 2025-11-18 08:04:21*
