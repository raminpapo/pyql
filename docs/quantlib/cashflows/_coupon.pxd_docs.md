# Documentation: _coupon.pxd

## File Metadata

- **Path:** `quantlib/cashflows/_coupon.pxd`
- **Size:** 1,120 bytes (31 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 2
- Lines of code: 31

## Source Code

```cython
from quantlib.types cimport *

from quantlib.time._date cimport Date, serial_type
from quantlib.time._daycounter cimport DayCounter
from quantlib._cashflow cimport CashFlow
from quantlib._interest_rate cimport InterestRate

cdef extern from 'ql/cashflows/coupon.hpp' namespace 'QuantLib' nogil:
    cdef cppclass Coupon(CashFlow):
        Coupon(const Date& paymentDate,
               Real nominal,
               const Date& accrualStartDate,
               const Date& accrualEndDate,
               const Date& refPeriodStart = Date(),
               const Date& refPeriodEnd = Date(),
               const Date& exCouponDate = Date())
        Date date()
        Date exCouponDate()
        Real nominal()
        const Date& accrualStartDate()
        const Date& accrualEndDate()
        const Date& referencePeriodStart()
        const Date& referencePeriodEnd()
        Time accrualPeriod()
        serial_type accrualDays()
        Rate rate() except +
        DayCounter dayCounter()
        Time accruedPeriod(const Date&)
        serial_type accruedDays(const Date&)
        Real accruedAmount(const Date&)

```

## Detailed Analysis

### Classes Defined

- `Coupon`

## Keywords Extracted

3 keywords identified (see `_coupon.pxd_kw.md`)

## Related Files

**Imported modules:**

- `CashFlow`
- `Date`
- `DayCounter`
- `InterestRate`
- `quantlib._cashflow`
- `quantlib._interest_rate`
- `quantlib.time._date`
- `quantlib.time._daycounter`
- `quantlib.types`

---
*Generated: 2025-11-18 08:04:21*
