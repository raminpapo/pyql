# Documentation: _fixedratebond.pxd

## File Metadata

- **Path:** `quantlib/instruments/bonds/_fixedratebond.pxd`
- **Size:** 1,405 bytes (29 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 2
- Lines of code: 29

## Source Code

```cython
from quantlib.types cimport Natural, Rate, Real
from libcpp cimport bool
from quantlib.time.businessdayconvention cimport BusinessDayConvention
from quantlib.time._calendar cimport Calendar
from quantlib.time._date cimport Date
from quantlib.time._period cimport Period
from quantlib.time._daycounter cimport DayCounter
from quantlib.time._schedule cimport Schedule
from libcpp.vector cimport vector
from .._bond cimport Bond

cdef extern from 'ql/instruments/bonds/fixedratebond.hpp' namespace 'QuantLib' nogil:
    cdef cppclass FixedRateBond(Bond):
        FixedRateBond(Natural settlementDays,
                      Real faceAmount,
                      const Schedule& schedule,
                      vector[Rate]& coupons,
                      const DayCounter& accrualDayCounter,
                      BusinessDayConvention paymentConvention,
                      Real redemption, # 100.0
                      const Date& issueDate, # Date()
                      const Calendar& payemntCalendar, # Calendar()
                      const Period& exCouponPeriod, # Period()
                      const Calendar& exCouponCalendar, # Calendar()
                      const BusinessDayConvention exCouponConvention, # Unadjusted,
                      bool exCouponEndOfMonth, # false
                      const DayCounter& firstPeriodDayCounter, # = DayCounter()
                      ) except +

```

## Detailed Analysis

### Classes Defined

- `FixedRateBond`

## Keywords Extracted

3 keywords identified (see `_fixedratebond.pxd_kw.md`)

## Related Files

**Imported modules:**

- `.._bond`
- `Bond`
- `BusinessDayConvention`
- `Calendar`
- `Date`
- `DayCounter`
- `Natural`
- `Period`
- `Schedule`
- `bool`
- `libcpp`
- `libcpp.vector`
- `quantlib.time._calendar`
- `quantlib.time._date`
- `quantlib.time._daycounter`

---
*Generated: 2025-11-18 08:04:21*
