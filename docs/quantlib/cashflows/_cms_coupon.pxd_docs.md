# Documentation: _cms_coupon.pxd

## File Metadata

- **Path:** `quantlib/cashflows/_cms_coupon.pxd`
- **Size:** 990 bytes (25 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 2
- Lines of code: 25

## Source Code

```cython
include '../types.pxi'

from libcpp cimport bool
from quantlib.handle cimport shared_ptr
from quantlib.time._date cimport Date
from quantlib.time._daycounter cimport DayCounter
from quantlib.indexes._swap_index cimport SwapIndex
from ._floating_rate_coupon cimport FloatingRateCoupon

cdef extern from 'ql/cashflows/cmscoupon.hpp' namespace 'QuantLib':
    cdef cppclass CmsCoupon(FloatingRateCoupon):
        CmsCoupon(const Date& paymentDate,
                  Real nominal,
                  const Date& startDate,
                  const Date& endDate,
                  Natural fixingDays,
                  const shared_ptr[SwapIndex]& index,
                  Real gearing, # = 1.0,
                  Spread spread, # = 0.0,
                  const Date& refPeriodStart, # = Date(),
                  const Date& refPeriodEnd, # = Date(),
                  const DayCounter& dayCounter, #= DayCounter(),
                  bool isInArrears)
        shared_ptr[SwapIndex]& swapIndex()

```

## Detailed Analysis

### Classes Defined

- `CmsCoupon`

## Keywords Extracted

3 keywords identified (see `_cms_coupon.pxd_kw.md`)

## Related Files

**Imported modules:**

- `._floating_rate_coupon`
- `Date`
- `DayCounter`
- `FloatingRateCoupon`
- `SwapIndex`
- `bool`
- `libcpp`
- `quantlib.handle`
- `quantlib.indexes._swap_index`
- `quantlib.time._date`
- `quantlib.time._daycounter`
- `shared_ptr`

---
*Generated: 2025-11-18 08:04:21*
