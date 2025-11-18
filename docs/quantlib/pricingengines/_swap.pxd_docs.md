# Documentation: _swap.pxd

## File Metadata

- **Path:** `quantlib/pricingengines/_swap.pxd`
- **Size:** 704 bytes (18 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 2
- Lines of code: 18

## Source Code

```cython
include '../types.pxi'

from quantlib.handle cimport Handle, optional
from quantlib.termstructures.yields._flat_forward cimport YieldTermStructure
from libcpp cimport bool
from quantlib.time._date cimport Date

from ._pricing_engine cimport PricingEngine

cdef extern from 'ql/pricingengines/swap/discountingswapengine.hpp' namespace 'QuantLib':

    cdef cppclass DiscountingSwapEngine(PricingEngine):
        DiscountingSwapEngine(const Handle[YieldTermStructure]& discount_curve,
                              optional[bool] includeSettlementDateFlows,
                              Date& settlementDate,
                              Date& npvDate)
        Handle[YieldTermStructure] discountCurve()

```

## Detailed Analysis

### Classes Defined

- `DiscountingSwapEngine`

## Keywords Extracted

3 keywords identified (see `_swap.pxd_kw.md`)

## Related Files

**Imported modules:**

- `._pricing_engine`
- `Date`
- `Handle`
- `PricingEngine`
- `YieldTermStructure`
- `bool`
- `libcpp`
- `quantlib.handle`
- `quantlib.termstructures.yields._flat_forward`
- `quantlib.time._date`

---
*Generated: 2025-11-18 08:04:21*
