# Documentation: _floating_rate_coupon.pxd

## File Metadata

- **Path:** `quantlib/cashflows/_floating_rate_coupon.pxd`
- **Size:** 1,625 bytes (37 lines)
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
from quantlib.types cimport Natural, Rate, Real, Spread
from libcpp cimport bool
from quantlib.handle cimport shared_ptr
from quantlib.time._date cimport Date
from quantlib.time._daycounter cimport DayCounter
from quantlib._cashflow cimport CashFlow
from quantlib._interest_rate cimport InterestRate
from quantlib.cashflows._coupon cimport Coupon
from ._coupon_pricer cimport FloatingRateCouponPricer
from quantlib.indexes._interest_rate_index cimport InterestRateIndex

cdef extern from 'ql/cashflows/floatingratecoupon.hpp' namespace 'QuantLib' nogil:
    cdef cppclass FloatingRateCoupon(Coupon):
        FloatingRateCoupon(const Date& paymentDate,
                           Real nominal,
                           const Date& startDate,
                           const Date& endDate,
                           Natural fixingDays,
                           const shared_ptr[InterestRateIndex] index,
                           Real gearing, #= 1.0,
                           Spread spread, #= 0.0,
                           const Date& refPeriodStart, #= Date(),
                           const Date& refPeriodEnd, #= Date(),
                           const DayCounter& dayCounter, #= DayCounter(),
                           bool isInArrears) #=false

        const shared_ptr[InterestRateIndex]& index()
        Natural fixingDays()
        Date fixingDate()
        Real gearing()
        Spread spread()
        Rate indexFixing()
        Rate convexityAdjustment() except +
        Rate adjustedFixing() except +
        bool isInArrears()
        void setPricer(const shared_ptr[FloatingRateCouponPricer]&)

```

## Detailed Analysis

### Classes Defined

- `FloatingRateCoupon`

## Keywords Extracted

3 keywords identified (see `_floating_rate_coupon.pxd_kw.md`)

## Related Files

**Imported modules:**

- `._coupon_pricer`
- `CashFlow`
- `Coupon`
- `Date`
- `DayCounter`
- `FloatingRateCouponPricer`
- `InterestRate`
- `InterestRateIndex`
- `Natural`
- `bool`
- `libcpp`
- `quantlib._cashflow`
- `quantlib._interest_rate`
- `quantlib.cashflows._coupon`
- `quantlib.handle`

---
*Generated: 2025-11-18 08:04:21*
