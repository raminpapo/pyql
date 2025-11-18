# Documentation: swaption_vol_discrete.pyx

## File Metadata

- **Path:** `quantlib/termstructures/volatility/swaption/swaption_vol_discrete.pyx`
- **Size:** 1,661 bytes (50 lines)
- **Language:** cython
- **Extension:** `.pyx`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 13
- Lines of code: 50

## Source Code

```cython
from libcpp.vector cimport vector
from cython.operator cimport preincrement as preinc, dereference as deref
from quantlib.time.date cimport period_from_qlperiod, date_from_qldate
cimport quantlib.time._period as _period
cimport quantlib.time._date as _date


cdef inline _svd.SwaptionVolatilityDiscrete* _get_svd(SwaptionVolatilityDiscrete vs):
    return <_svd.SwaptionVolatilityDiscrete*> vs.as_ptr()

cdef class SwaptionVolatilityDiscrete(SwaptionVolatilityStructure):

    @property
    def option_tenors(self):
        cdef vector[_period.Period].const_iterator it = \
                _get_svd(self).optionTenors().const_begin()
        cdef list r = []
        while it != _get_svd(self).optionTenors().const_end():
            r.append(period_from_qlperiod(deref(it)))
            preinc(it)
        return r

    @property
    def option_dates(self):
        cdef vector[_date.Date].const_iterator it = \
                _get_svd(self).optionDates().const_begin()
        cdef list r = []
        while it != _get_svd(self).optionDates().const_end():
            r.append(date_from_qldate(deref(it)))
            preinc(it)
        return r

    @property
    def option_times(self):
        return _get_svd(self).optionTimes()

    @property
    def swap_tenors(self):
        cdef vector[_period.Period].const_iterator it = \
                _get_svd(self).swapTenors().const_begin()
        cdef list r = []
        while it != _get_svd(self).swapTenors().const_end():
            r.append(period_from_qlperiod(deref(it)))
            preinc(it)
        return r

    @property
    def swap_lengths(self):
        return _get_svd(self).swapLengths()

```

## Detailed Analysis

### Classes Defined

- `SwaptionVolatilityDiscrete`

### Functions/Methods

- `option_tenors()`
- `option_dates()`
- `option_times()`
- `swap_tenors()`
- `swap_lengths()`

## Keywords Extracted

10 keywords identified (see `swaption_vol_discrete.pyx_kw.md`)

## Related Files

**Imported modules:**

- `cython.operator`
- `libcpp.vector`
- `period_from_qlperiod`
- `preincrement`
- `quantlib.time._date`
- `quantlib.time._period`
- `quantlib.time.date`
- `vector`

---
*Generated: 2025-11-18 08:04:21*
