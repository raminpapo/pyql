# Documentation: _bond_helpers.pxd

## File Metadata

- **Path:** `quantlib/termstructures/yields/_bond_helpers.pxd`
- **Size:** 1,677 bytes (45 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 2
- Functions/Methods: 3
- Lines of code: 45

## Source Code

```cython
from quantlib.types cimport Natural, Rate, Real
from libcpp cimport bool
from libcpp.vector cimport vector
from quantlib.handle cimport shared_ptr, Handle

from quantlib._quote cimport Quote
from quantlib.instruments._bond cimport Bond
from quantlib.termstructures._helpers cimport BootstrapHelper
from quantlib.time.businessdayconvention cimport BusinessDayConvention
from quantlib.time._calendar cimport Calendar
from quantlib.time._date cimport Date
from quantlib.time._daycounter cimport DayCounter
from quantlib.time._period cimport Period
from quantlib.time._schedule cimport Schedule
from ._flat_forward cimport YieldTermStructure
from ._rate_helpers cimport RateHelper


cdef extern from 'ql/termstructures/yield/bondhelpers.hpp' namespace 'QuantLib' nogil:

    cdef cppclass BondHelper(RateHelper):
        BondHelper(
            Handle[Quote]& cleanPrice,
            shared_ptr[Bond]& bond,
            Bond.Price.Type Type) except +

    cdef cppclass FixedRateBondHelper(BondHelper):
        FixedRateBondHelper(
            Handle[Quote]& cleanPrice,
            Natural settlementDays,
            Real faceAmount,
            Schedule& schedule,
            vector[Rate]& coupons,
            DayCounter& dayCounter,
            int paymentConv,  # Following
            Real redemption,  # 100.0
            Date& issueDate,  # Date()
            Calendar& paymentCalendar, # Calendar()
            Period& exCouponPeriod, # =Period()
            Calendar& exCouponCalendar, # = Calendar()
            BusinessDayConvention exCouponConvention, # = Unadjusted
            bool exCouponEndOfMonth, # = False
            Bond.Price.Type Type
        ) except +

```

## Detailed Analysis

### Classes Defined

- `BondHelper`
- `FixedRateBondHelper`

## Keywords Extracted

4 keywords identified (see `_bond_helpers.pxd_kw.md`)

## Related Files

**Imported modules:**

- `._flat_forward`
- `._rate_helpers`
- `Bond`
- `BootstrapHelper`
- `BusinessDayConvention`
- `Calendar`
- `Date`
- `DayCounter`
- `Natural`
- `Period`
- `Quote`
- `RateHelper`
- `Schedule`
- `YieldTermStructure`
- `bool`

---
*Generated: 2025-11-18 08:04:21*
