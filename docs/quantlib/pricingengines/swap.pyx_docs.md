# Documentation: swap.pyx

## File Metadata

- **Path:** `quantlib/pricingengines/swap.pyx`
- **Size:** 1,150 bytes (29 lines)
- **Language:** cython
- **Extension:** `.pyx`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 3
- Lines of code: 29

## Source Code

```cython
from cython.operator cimport dereference as deref

from libcpp cimport bool
from quantlib.handle cimport shared_ptr, optional
from quantlib.pricingengines.vanilla.vanilla cimport PricingEngine
from quantlib.termstructures.yield_term_structure cimport HandleYieldTermStructure

cimport quantlib.pricingengines._swap as _swap
cimport quantlib.termstructures._yield_term_structure as _yts
from quantlib.time.date cimport Date

cdef class DiscountingSwapEngine(PricingEngine):

    def __init__(self, HandleYieldTermStructure discount_curve not None,
                 include_settlement_date_flows=None,
                 Date settlement_date=Date(),
                 Date npv_date=Date()):
        cdef optional[bool] include_settlement_date_flows_opt
        if include_settlement_date_flows is not None:
            include_settlement_date_flows_opt = <bool>include_settlement_date_flows
        self._thisptr.reset(
            new _swap.DiscountingSwapEngine(
                discount_curve.handle,
                include_settlement_date_flows_opt,
                settlement_date._thisptr,
                npv_date._thisptr
            )
        )

```

## Detailed Analysis

### Classes Defined

- `DiscountingSwapEngine`

### Functions/Methods

- `__init__()`

## Keywords Extracted

4 keywords identified (see `swap.pyx_kw.md`)

## Related Files

**Imported modules:**

- `Date`
- `HandleYieldTermStructure`
- `PricingEngine`
- `bool`
- `cython.operator`
- `dereference`
- `libcpp`
- `quantlib.handle`
- `quantlib.pricingengines._swap`
- `quantlib.pricingengines.vanilla.vanilla`
- `quantlib.termstructures._yield_term_structure`
- `quantlib.termstructures.yield_term_structure`
- `quantlib.time.date`
- `shared_ptr`

---
*Generated: 2025-11-18 08:04:21*
