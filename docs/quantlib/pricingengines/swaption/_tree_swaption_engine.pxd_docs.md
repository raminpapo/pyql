# Documentation: _tree_swaption_engine.pxd

## File Metadata

- **Path:** `quantlib/pricingengines/swaption/_tree_swaption_engine.pxd`
- **Size:** 887 bytes (16 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 2
- Lines of code: 16

## Source Code

```cython
from quantlib.handle cimport Handle, shared_ptr
from quantlib.types cimport Size
from quantlib.models.shortrate._onefactor_model cimport ShortRateModel
from quantlib.termstructures._yield_term_structure cimport YieldTermStructure
from quantlib._time_grid cimport TimeGrid
from .._pricing_engine cimport PricingEngine

cdef extern from 'ql/pricingengines/swaption/treeswaptionengine.hpp' namespace 'QuantLib':
    cdef cppclass TreeSwaptionEngine(PricingEngine):
        TreeSwaptionEngine(const shared_ptr[ShortRateModel],
                           const Size time_steps,
                           Handle[YieldTermStructure] term_structure) # = Handle[YieldTermStructure]()
        TreeSwaptionEngine(shared_ptr[ShortRateModel],
                           const TimeGrid time_grid,
                           Handle[YieldTermStructure] term_structure) # = Handle[YieldTermStructure]()

```

## Detailed Analysis

### Classes Defined

- `TreeSwaptionEngine`

## Keywords Extracted

3 keywords identified (see `_tree_swaption_engine.pxd_kw.md`)

## Related Files

**Imported modules:**

- `.._pricing_engine`
- `Handle`
- `PricingEngine`
- `ShortRateModel`
- `Size`
- `TimeGrid`
- `YieldTermStructure`
- `quantlib._time_grid`
- `quantlib.handle`
- `quantlib.models.shortrate._onefactor_model`
- `quantlib.termstructures._yield_term_structure`
- `quantlib.types`

---
*Generated: 2025-11-18 08:04:21*
