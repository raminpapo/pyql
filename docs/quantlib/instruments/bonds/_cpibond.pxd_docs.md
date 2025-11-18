# Documentation: _cpibond.pxd

## File Metadata

- **Path:** `quantlib/instruments/bonds/_cpibond.pxd`
- **Size:** 1,553 bytes (37 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 2
- Lines of code: 37

## Source Code

```cython
from quantlib.types cimport Natural, Rate, Real
from libcpp cimport bool
from libcpp.vector cimport vector
from .._bond cimport Bond

from quantlib.time.businessdayconvention cimport BusinessDayConvention
from quantlib.time._calendar cimport Calendar
from quantlib.time._date cimport Date
from quantlib.time._daycounter cimport DayCounter
from quantlib.time._period cimport Period
from quantlib.time._schedule cimport Schedule
from quantlib.handle cimport shared_ptr
from quantlib.indexes._inflation_index cimport ZeroInflationIndex

from .cpibond cimport InterpolationType

cdef extern from 'ql/instruments/bonds/cpibond.hpp' namespace 'QuantLib' nogil:
    cdef cppclass CPIBond(Bond):
        CPIBond(Natural settlementDays,
                Real faceAmount,
                bool growthOnly,
                Real baseCPI,
                const Period& observationLag,
                shared_ptr[ZeroInflationIndex]& cpiIndex,
                InterpolationType observationInterpolation,
                const Schedule& schedule,
                vector[Rate]& coupons,
                const DayCounter& accrualDayCounter,
                BusinessDayConvention paymentConvention,
                const Date& issueDate, # Date()
                const Calendar& paymentCalendar, #Calendar()
                const Period& exCouponPeriod, # Period()
                const Calendar& exCouponCalendar, # Calendar()
                const BusinessDayConvention exCouponConvention,  # Unadjusted
                bool exCouponEndOfMonth # false
        ) except +

```

## Detailed Analysis

### Classes Defined

- `CPIBond`

## Keywords Extracted

3 keywords identified (see `_cpibond.pxd_kw.md`)

## Related Files

**Imported modules:**

- `.._bond`
- `.cpibond`
- `Bond`
- `BusinessDayConvention`
- `Calendar`
- `Date`
- `DayCounter`
- `InterpolationType`
- `Natural`
- `Period`
- `Schedule`
- `ZeroInflationIndex`
- `bool`
- `libcpp`
- `libcpp.vector`

---
*Generated: 2025-11-18 08:04:21*
