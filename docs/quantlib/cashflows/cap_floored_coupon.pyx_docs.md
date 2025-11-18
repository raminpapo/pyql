# Documentation: cap_floored_coupon.pyx

## File Metadata

- **Path:** `quantlib/cashflows/cap_floored_coupon.pyx`
- **Size:** 4,643 bytes (129 lines)
- **Language:** cython
- **Extension:** `.pyx`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 3
- Functions/Methods: 19
- Lines of code: 129

## Source Code

```cython
include '../types.pxi'
from libcpp cimport bool
from cython.operator cimport dereference as deref
from quantlib.utilities.null cimport Null
from quantlib.handle cimport shared_ptr, static_pointer_cast
from quantlib.cashflows.coupon_pricer cimport FloatingRateCouponPricer
from quantlib.indexes.ibor_index cimport IborIndex
from quantlib.indexes.swap_index cimport SwapIndex
from quantlib.time.date cimport Date, Period
from quantlib.time.daycounter cimport DayCounter

from .._cashflow cimport CashFlow
from . cimport _floating_rate_coupon as _frc
cimport quantlib.indexes._ibor_index as _ii
cimport quantlib.indexes._swap_index as _si

cdef class CappedFlooredCoupon(FloatingRateCoupon):
    def __init__(self, FloatingRateCoupon underlying not None,
                 Rate cap=Null[Real](),
                 Rate floor=Null[Real]()):
        self._thisptr = shared_ptr[CashFlow](new _cfc.CappedFlooredCoupon(
            static_pointer_cast[_frc.FloatingRateCoupon](underlying._thisptr),
            cap,
            floor))

    cdef inline _cfc.CappedFlooredCoupon* as_ptr(self):
        return <_cfc.CappedFlooredCoupon*>self._thisptr.get()

    @property
    def cap(self):
        cdef Real temp = self.as_ptr().cap()
        if temp != Null[Real]():
            return temp

    @property
    def floor(self):
        cdef Real temp = self.as_ptr().floor()
        if temp != Null[Real]():
            return temp

    @property
    def effective_cap(self):
        cdef Real temp = self.as_ptr().effectiveCap()
        if temp != Null[Real]():
            return temp

    @property
    def effective_floor(self):
        cdef Real temp = self.as_ptr().effectiveFloor()
        if temp != Null[Real]():
            return temp

    @property
    def is_capped(self):
        return self.as_ptr().isCapped()

    @property
    def is_floored(self):
        return (<_cfc.CappedFlooredCoupon*>self._thisptr.get()).isFloored()

    @property
    def underlying(self):
        cdef FloatingRateCoupon instance = FloatingRateCoupon.__new__(FloatingRateCoupon)
        instance._thisptr = static_pointer_cast[CashFlow](
            (<_cfc.CappedFlooredCoupon*>self._thisptr.get()).underlying())
        return instance

cdef class CappedFlooredIborCoupon(CappedFlooredCoupon):
    def __init__(self, Date payment_date not None,
                 Real nominal,
                 Date start_date not None,
                 Date end_date not None,
                 Natural fixing_days,
                 IborIndex index not None,
                 Real gearing=1.,
                 Spread spread=0.,
                 Rate cap=Null[Real](),
                 Rate floor=Null[Real](),
                 Date ref_period_start=Date(),
                 Date ref_period_end=Date(),
                 DayCounter day_counter=DayCounter(),
                 bool is_in_arrears=False):
        self._thisptr = shared_ptr[CashFlow](new _cfc.CappedFlooredIborCoupon(
                payment_date._thisptr,
                nominal,
                start_date._thisptr,
                end_date._thisptr,
                fixing_days,
                static_pointer_cast[_ii.IborIndex](index._thisptr),
                gearing,
                spread,
                cap,
                floor,
                ref_period_start._thisptr,
                ref_period_end._thisptr,
                deref(day_counter._thisptr),
                is_in_arrears))

cdef class CappedFlooredCmsCoupon(CappedFlooredCoupon):
    def __init__(self, Date payment_date not None,
                 Real nominal,
                 Date start_date not None,
                 Date end_date not None,
                 Natural fixing_days,
                 SwapIndex index not None,
                 Real gearing=1.,
                 Spread spread=0.,
                 Rate cap=Null[Real](),
                 Rate floor=Null[Real](),
                 Date ref_period_start=Date(),
                 Date ref_period_end=Date(),
                 DayCounter day_counter=DayCounter(),
                 bool is_in_arrears=False):
        self._thisptr = shared_ptr[CashFlow](new _cfc.CappedFlooredCmsCoupon(
                payment_date._thisptr,
                nominal,
                start_date._thisptr,
                end_date._thisptr,
                fixing_days,
                static_pointer_cast[_si.SwapIndex](index._thisptr),
                gearing,
                spread,
                cap,
                floor,
                ref_period_start._thisptr,
                ref_period_end._thisptr,
                deref(day_counter._thisptr),
                is_in_arrears))

```

## Detailed Analysis

### Classes Defined

- `CappedFlooredCoupon`
- `CappedFlooredIborCoupon`
- `CappedFlooredCmsCoupon`

### Functions/Methods

- `__init__()`
- `cap()`
- `floor()`
- `effective_cap()`
- `effective_floor()`
- `is_capped()`
- `is_floored()`
- `underlying()`
- `__init__()`
- `__init__()`

## Keywords Extracted

15 keywords identified (see `cap_floored_coupon.pyx_kw.md`)

## Related Files

**Imported modules:**

- `.`
- `.._cashflow`
- `CashFlow`
- `Date`
- `DayCounter`
- `FloatingRateCouponPricer`
- `IborIndex`
- `Null`
- `SwapIndex`
- `_floating_rate_coupon`
- `bool`
- `cython.operator`
- `dereference`
- `libcpp`
- `quantlib.cashflows.coupon_pricer`

---
*Generated: 2025-11-18 08:04:21*
