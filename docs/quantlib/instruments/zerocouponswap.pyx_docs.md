# Documentation: zerocouponswap.pyx

## File Metadata

- **Path:** `quantlib/instruments/zerocouponswap.pyx`
- **Size:** 1,077 bytes (25 lines)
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
from quantlib.types cimport Real, Natural
from quantlib.handle cimport static_pointer_cast
from quantlib.time.date cimport Date
from quantlib.time.calendar cimport Calendar
from quantlib.time.businessdayconvention cimport BusinessDayConvention, Following
from quantlib.indexes.ibor_index cimport IborIndex
from quantlib.indexes cimport _ibor_index as _ib
from . cimport _zerocouponswap as _zcs

cdef class ZeroCouponSwap(Swap):
    def __init__(self, Type type, Real nominal, Date start_date, Date maturity, Real fixed_payment, IborIndex ibor_index, Calendar payment_calendar, BusinessDayConvention payment_convention=Following, Natural payment_delay=0):
        self._thisptr.reset(
            new _zcs.ZeroCouponSwap(
                type,
                nominal,
                start_date._thisptr,
                maturity._thisptr,
                fixed_payment,
                static_pointer_cast[_ib.IborIndex](ibor_index._thisptr),
                payment_calendar._thisptr,
                payment_convention,
                payment_delay
            )
        )

```

## Detailed Analysis

### Classes Defined

- `ZeroCouponSwap`

### Functions/Methods

- `__init__()`

## Keywords Extracted

3 keywords identified (see `zerocouponswap.pyx_kw.md`)

## Related Files

**Imported modules:**

- `.`
- `BusinessDayConvention`
- `Calendar`
- `Date`
- `IborIndex`
- `Real`
- `_ibor_index`
- `_zerocouponswap`
- `quantlib.handle`
- `quantlib.indexes`
- `quantlib.indexes.ibor_index`
- `quantlib.time.businessdayconvention`
- `quantlib.time.calendar`
- `quantlib.time.date`
- `quantlib.types`

---
*Generated: 2025-11-18 08:04:21*
