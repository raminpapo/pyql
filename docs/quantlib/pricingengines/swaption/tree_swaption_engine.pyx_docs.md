# Documentation: tree_swaption_engine.pyx

## File Metadata

- **Path:** `quantlib/pricingengines/swaption/tree_swaption_engine.pyx`
- **Size:** 1,357 bytes (25 lines)
- **Language:** cython
- **Extension:** `.pyx`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 2
- Lines of code: 25

## Source Code

```cython
from quantlib.handle cimport Handle, shared_ptr, static_pointer_cast
from quantlib.types cimport Size
cimport quantlib.models._model as _mo
from quantlib.models.model cimport ShortRateModel
from quantlib.termstructures.yield_term_structure cimport HandleYieldTermStructure
from quantlib.time_grid cimport TimeGrid
from . cimport _tree_swaption_engine as _tse

cdef class TreeSwaptionEngine(PricingEngine):
    def __init__(self, ShortRateModel model, time_steps_or_time_grid, HandleYieldTermStructure term_structure=HandleYieldTermStructure()):
        if isinstance(time_steps_or_time_grid, TimeGrid):
            self._thisptr.reset(
                new _tse.TreeSwaptionEngine(static_pointer_cast[_mo.ShortRateModel](model._thisptr),
                                            (<TimeGrid>time_steps_or_time_grid)._thisptr,
                                            term_structure.handle)
            )
        elif isinstance(time_steps_or_time_grid, int):
            self._thisptr.reset(
                new _tse.TreeSwaptionEngine(static_pointer_cast[_mo.ShortRateModel](model._thisptr),
                                            <Size>time_steps_or_time_grid,
                                            term_structure.handle)
            )
        else:
            raise ValueError("needs to pass either a number of time steps or a TimeGrid")

```

## Detailed Analysis

### Classes Defined

- `TreeSwaptionEngine`

### Functions/Methods

- `__init__()`

## Keywords Extracted

3 keywords identified (see `tree_swaption_engine.pyx_kw.md`)

## Related Files

**Imported modules:**

- `.`
- `Handle`
- `HandleYieldTermStructure`
- `ShortRateModel`
- `Size`
- `TimeGrid`
- `_tree_swaption_engine`
- `quantlib.handle`
- `quantlib.models._model`
- `quantlib.models.model`
- `quantlib.termstructures.yield_term_structure`
- `quantlib.time_grid`
- `quantlib.types`

---
*Generated: 2025-11-18 08:04:21*
