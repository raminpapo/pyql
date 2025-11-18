# Documentation: cms_spread_coupon.pyx

## File Metadata

- **Path:** `quantlib/experimental/coupons/cms_spread_coupon.pyx`
- **Size:** 3,124 bytes (82 lines)
- **Language:** cython
- **Extension:** `.pyx`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 2
- Functions/Methods: 6
- Lines of code: 82

## Source Code

```cython
include '../../types.pxi'
from libcpp cimport bool
from cython.operator cimport dereference as deref

from quantlib.utilities.null cimport Null
from quantlib.handle cimport shared_ptr, static_pointer_cast
from quantlib.time.date cimport Date
from quantlib.time.daycounter cimport DayCounter
from .swap_spread_index cimport SwapSpreadIndex
from . cimport _cms_spread_coupon as _csc
from . cimport _swap_spread_index as _ssi
cimport quantlib._index as _ii
cimport quantlib._cashflow as _cf

cdef class CmsSpreadCoupon(FloatingRateCoupon):
    def __init__(self, Date payment_date not None,
            Real nominal,
            Date start_date not None,
            Date end_date not None,
            Natural fixing_days,
            SwapSpreadIndex index not None,
            Real gearing=1.,
            Real spread=0.,
            Date ref_period_start=Date(),
            Date ref_period_end=Date(),
            DayCounter day_counter=DayCounter(),
            bool is_in_arrears=False):
        self._thisptr = shared_ptr[_cf.CashFlow](
                new _csc.CmsSpreadCoupon(
                    payment_date._thisptr,
                    nominal,
                    start_date._thisptr,
                    end_date._thisptr,
                    fixing_days,
                    static_pointer_cast[_ssi.SwapSpreadIndex](index._thisptr),
                    gearing,
                    spread,
                    ref_period_start._thisptr,
                    ref_period_end._thisptr,
                    deref(day_counter._thisptr),
                    is_in_arrears))

    @property
    def swap_spread_index(self):
        cdef SwapSpreadIndex instance = SwapSpreadIndex.__new__(SwapSpreadIndex)
        instance._thisptr = static_pointer_cast[_ii.Index](
            (<_csc.CmsSpreadCoupon*>self._thisptr.get()).swapSpreadIndex())
        return instance


cdef class CappedFlooredCmsSpreadCoupon(CappedFlooredCoupon):
    def __init__(self, Date payment_date not None,
                 Real nominal,
                 Date start_date not None,
                 Date end_date not None,
                 Natural fixing_days,
                 SwapSpreadIndex index not None,
                 Real gearing=1.,
                 Spread spread=0.,
                 Rate cap=Null[Real](),
                 Rate floor=Null[Real](),
                 Date ref_period_start=Date(),
                 Date ref_period_end=Date(),
                 DayCounter day_counter=DayCounter(),
                 bool is_in_arrears=False):
        self._thisptr = shared_ptr[_cf.CashFlow](
            new _csc.CappedFlooredCmsSpreadCoupon(
                payment_date._thisptr,
                nominal,
                start_date._thisptr,
                end_date._thisptr,
                fixing_days,
                static_pointer_cast[_ssi.SwapSpreadIndex](index._thisptr),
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

- `CmsSpreadCoupon`
- `CappedFlooredCmsSpreadCoupon`

### Functions/Methods

- `__init__()`
- `swap_spread_index()`
- `__init__()`

## Keywords Extracted

6 keywords identified (see `cms_spread_coupon.pyx_kw.md`)

## Related Files

**Imported modules:**

- `.`
- `.swap_spread_index`
- `Date`
- `DayCounter`
- `Null`
- `SwapSpreadIndex`
- `_cms_spread_coupon`
- `_swap_spread_index`
- `bool`
- `cython.operator`
- `dereference`
- `libcpp`
- `quantlib._cashflow`
- `quantlib._index`
- `quantlib.handle`

---
*Generated: 2025-11-18 08:04:21*
