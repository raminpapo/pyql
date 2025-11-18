# Documentation: coupon.pyx

## File Metadata

- **Path:** `quantlib/cashflows/coupon.pyx`
- **Size:** 1,829 bytes (64 lines)
- **Language:** cython
- **Extension:** `.pyx`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 15
- Lines of code: 64

## Source Code

```cython
from cython.operator cimport dereference as deref
from quantlib.handle cimport shared_ptr
from quantlib.time.date cimport Date, date_from_qldate
cimport quantlib.time._date as _date
from quantlib.time.daycounter cimport DayCounter
cimport quantlib.time._daycounter as _dc
cimport quantlib._cashflow as _cf

cdef class Coupon(CashFlow):

    cdef inline _coupon.Coupon* _get_coupon(self):
        return <_coupon.Coupon*>self._thisptr.get()

    @property
    def nominal(self):
        return self._get_coupon().nominal()

    @property
    def accrual_start_date(self):
        return date_from_qldate(
            self._get_coupon().accrualStartDate())

    @property
    def accrual_end_date(self):
        return date_from_qldate(
            self._get_coupon().accrualEndDate())

    @property
    def reference_period_start(self):
        return date_from_qldate(
            self._get_coupon().referencePeriodStart())

    @property
    def reference_period_end(self):
        return date_from_qldate(
            self._get_coupon().referencePeriodEnd())

    @property
    def accrual_days(self):
        return self._get_coupon().accrualDays()

    @property
    def accrual_period(self):
        return self._get_coupon().accrualPeriod()

    def accrued_period(self, Date date):
        return self._get_coupon().accruedPeriod(date._thisptr)

    def accrued_days(self, Date date):
        return self._get_coupon().accruedDays(date._thisptr)

    def accrued_amount(self, Date date):
        return self._get_coupon().accruedAmount(date._thisptr)

    @property
    def rate(self):
        return self._get_coupon().rate()

    @property
    def day_counter(self):
        cdef DayCounter dc = DayCounter.__new__(DayCounter)
        dc._thisptr = new _dc.DayCounter(self._get_coupon().dayCounter())
        return dc

```

## Detailed Analysis

### Classes Defined

- `Coupon`

### Functions/Methods

- `nominal()`
- `accrual_start_date()`
- `accrual_end_date()`
- `reference_period_start()`
- `reference_period_end()`
- `accrual_days()`
- `accrual_period()`
- `accrued_period()`
- `accrued_days()`
- `accrued_amount()`
- `rate()`
- `day_counter()`

## Keywords Extracted

16 keywords identified (see `coupon.pyx_kw.md`)

## Related Files

**Imported modules:**

- `Date`
- `DayCounter`
- `cython.operator`
- `dereference`
- `quantlib._cashflow`
- `quantlib.handle`
- `quantlib.time._date`
- `quantlib.time._daycounter`
- `quantlib.time.date`
- `quantlib.time.daycounter`
- `shared_ptr`

---
*Generated: 2025-11-18 08:04:21*
