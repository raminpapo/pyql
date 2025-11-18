# Documentation: swaption_constant_vol.pyx

## File Metadata

- **Path:** `quantlib/termstructures/volatility/swaption/swaption_constant_vol.pyx`
- **Size:** 3,145 bytes (86 lines)
- **Language:** cython
- **Extension:** `.pyx`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 4
- Lines of code: 86

## Source Code

```cython
from quantlib.types cimport Natural, Real, Volatility
from libcpp cimport bool
from libcpp.vector cimport vector
from cython.operator cimport dereference as deref
from quantlib.handle cimport make_shared

from quantlib.time.date cimport Date
from quantlib.time.calendar cimport Calendar
from quantlib.time.businessdayconvention cimport BusinessDayConvention
from quantlib.time.daycounter cimport DayCounter
from quantlib.quote cimport Quote
from ..volatilitytype cimport VolatilityType
from ..._vol_term_structure cimport VolatilityTermStructure
from . cimport _swaption_constant_vol as _scv

cdef class ConstantSwaptionVolatility(SwaptionVolatilityStructure):

    def __init__(self, Natural settlement_days,
                 Calendar calendar not None,
                 BusinessDayConvention bdc,
                 volatility,
                 DayCounter day_counter not None,
                 VolatilityType vol_type=VolatilityType.ShiftedLognormal,
                 Real shift=0.):

        if isinstance(volatility, float):
            self._derived_ptr = make_shared[_scv.ConstantSwaptionVolatility](
                settlement_days,
                calendar._thisptr,
                bdc,
                <Volatility>volatility,
                deref(day_counter._thisptr),
                vol_type,
                shift
            )
        elif isinstance(volatility, Quote):
            self._derived_ptr = make_shared[_scv.ConstantSwaptionVolatility](
                settlement_days,
                calendar._thisptr,
                bdc,
                (<Quote>volatility).handle(),
                deref(day_counter._thisptr),
                vol_type,
                shift
            )
        else:
            raise TypeError
        self._thisptr = self._derived_ptr



    @classmethod
    def from_reference_date(cls, Date reference_date not None,
                            Calendar calendar not None,
                            BusinessDayConvention bdc,
                            volatility,
                            DayCounter day_counter not None,
                            VolatilityType vol_type=VolatilityType.ShiftedLognormal,
                            Real shift=0.):

        cdef ConstantSwaptionVolatility instance = cls.__new__(cls)
        if isinstance(volatility, float):
            instance._derived_ptr = make_shared[_scv.ConstantSwaptionVolatility](
                reference_date._thisptr,
                calendar._thisptr,
                bdc,
                (<Volatility>volatility),
                deref(day_counter._thisptr),
                vol_type,
                shift
            )
        elif isinstance(volatility, Quote):
            instance._derived_ptr = make_shared[_scv.ConstantSwaptionVolatility](
                reference_date._thisptr,
                calendar._thisptr,
                bdc,
                (<Quote>volatility).handle(),
                deref(day_counter._thisptr),
                vol_type,
                shift
            )
        else:
            raise TypeError
        instance._thisptr = instance._derived_ptr
        return instance

```

## Detailed Analysis

### Classes Defined

- `ConstantSwaptionVolatility`

### Functions/Methods

- `__init__()`
- `from_reference_date()`

## Keywords Extracted

4 keywords identified (see `swaption_constant_vol.pyx_kw.md`)

## Related Files

**Imported modules:**

- `.`
- `..._vol_term_structure`
- `..volatilitytype`
- `BusinessDayConvention`
- `Calendar`
- `Date`
- `DayCounter`
- `Natural`
- `Quote`
- `VolatilityTermStructure`
- `VolatilityType`
- `_swaption_constant_vol`
- `bool`
- `cython.operator`
- `dereference`

---
*Generated: 2025-11-18 08:04:21*
