# Documentation: _zerocouponswap.pxd

## File Metadata

- **Path:** `quantlib/instruments/_zerocouponswap.pxd`
- **Size:** 1,431 bytes (32 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 2
- Lines of code: 32

## Source Code

```cython
from quantlib.types cimport Natural, Rate, Real
from quantlib.handle cimport shared_ptr
from quantlib.time._calendar cimport BusinessDayConvention, Calendar
from quantlib.time._date cimport Date
from quantlib.time._daycounter cimport DayCounter
from quantlib.indexes._ibor_index cimport IborIndex
from .swap cimport Type
from ._swap cimport Swap

cdef extern from "ql/instruments/zerocouponswap.hpp" namespace "QuantLib" nogil:
    cdef cppclass ZeroCouponSwap(Swap):
        ZeroCouponSwap(Type type,
                       Real baseNominal,
                       const Date& startDate,
                       const Date& maturityDate,
                       Real fixedPayment,
                       shared_ptr[IborIndex] iborIndex,
                       const Calendar& paymentCalendar,
                       BusinessDayConvention paymentConvention,# = Following,
                       Natural paymentDelay) # = 0

        ZeroCouponSwap(Type type,
                       Real baseNominal,
                       const Date& startDate,
                       const Date& maturityDate,
                       Rate fixedRate,
                       const DayCounter& fixedDayCounter,
                       shared_ptr[IborIndex] iborIndex,
                       const Calendar& paymentCalendar,
                       BusinessDayConvention paymentConvention,# = Following,
                       Natural paymentDelay) # = 0)

```

## Detailed Analysis

### Classes Defined

- `ZeroCouponSwap`

## Keywords Extracted

3 keywords identified (see `_zerocouponswap.pxd_kw.md`)

## Related Files

**Imported modules:**

- `._swap`
- `.swap`
- `BusinessDayConvention`
- `Date`
- `DayCounter`
- `IborIndex`
- `Natural`
- `Swap`
- `Type`
- `quantlib.handle`
- `quantlib.indexes._ibor_index`
- `quantlib.time._calendar`
- `quantlib.time._date`
- `quantlib.time._daycounter`
- `quantlib.types`

---
*Generated: 2025-11-18 08:04:21*
