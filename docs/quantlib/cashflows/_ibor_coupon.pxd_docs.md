# Documentation: _ibor_coupon.pxd

## File Metadata

- **Path:** `quantlib/cashflows/_ibor_coupon.pxd`
- **Size:** 1,792 bytes (44 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 2
- Functions/Methods: 4
- Lines of code: 44

## Source Code

```cython
include '../types.pxi'

from libcpp cimport bool
from quantlib.handle cimport shared_ptr
from quantlib.time._date cimport Date
from quantlib.time._daycounter cimport DayCounter
from quantlib._cashflow cimport CashFlow
from quantlib._interest_rate cimport InterestRate
from quantlib.cashflows._floating_rate_coupon cimport FloatingRateCoupon
from quantlib.indexes._ibor_index cimport IborIndex

cdef extern from 'ql/cashflows/iborcoupon.hpp' namespace 'QuantLib':
    cdef cppclass IborCoupon(FloatingRateCoupon):
        IborCoupon(const Date& paymentDate,
                   Real nominal,
                   const Date& startDate,
                   const Date& endDate,
                   Natural fixingDays,
                   const shared_ptr[IborIndex]& index,
                   Real gearing, #= 1.0,
                   Spread spread, #= 0.0,
                   const Date& refPeriodStart, #= Date(),
                   const Date& refPeriodEnd, #= Date(),
                   const DayCounter& dayCounter, #= DayCounter(),
                   bool isInArrears) #=false

        const shared_ptr[IborIndex]& ibor_index()
        const Date fixing_end_date()
        Rate index_fixing()

cdef extern from "ql/cashflows/iborcoupon.hpp" namespace "QuantLib::IborCoupon":
    cdef cppclass Settings:
        @staticmethod
        Settings& instance()
        void createAtParCoupons()

        # When called, IborCoupons are created as par coupons instead of indexed coupons.
        void createIndexedCoupons()

        # If true the IborCoupons are created as par coupons and vice versa.
        # The default depends on the compiler flag QL_USE_INDEXED_COUPON and can be overwritten by
        #    createAtParCoupons() and createIndexedCoupons() */
        bool usingAtParCoupons() const

```

## Detailed Analysis

### Classes Defined

- `IborCoupon`
- `Settings`

## Keywords Extracted

5 keywords identified (see `_ibor_coupon.pxd_kw.md`)

## Related Files

**Imported modules:**

- `CashFlow`
- `Date`
- `DayCounter`
- `FloatingRateCoupon`
- `IborIndex`
- `InterestRate`
- `bool`
- `libcpp`
- `quantlib._cashflow`
- `quantlib._interest_rate`
- `quantlib.cashflows._floating_rate_coupon`
- `quantlib.handle`
- `quantlib.indexes._ibor_index`
- `quantlib.time._date`
- `quantlib.time._daycounter`

---
*Generated: 2025-11-18 08:04:21*
