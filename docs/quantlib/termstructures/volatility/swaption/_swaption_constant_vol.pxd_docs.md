# Documentation: _swaption_constant_vol.pxd

## File Metadata

- **Path:** `quantlib/termstructures/volatility/swaption/_swaption_constant_vol.pxd`
- **Size:** 2,593 bytes (52 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 2
- Lines of code: 52

## Source Code

```cython
from quantlib.types cimport Natural, Real, Volatility
from libcpp cimport bool
from quantlib.handle cimport Handle
from quantlib._quote cimport Quote
from quantlib.time._date cimport Date, Period
from quantlib.time._daycounter cimport DayCounter
from quantlib.time._calendar cimport Calendar
from quantlib.time.businessdayconvention cimport BusinessDayConvention
from ._swaption_vol_structure cimport \
        SwaptionVolatilityStructure
from ..volatilitytype cimport VolatilityType


cdef extern from 'ql/termstructures/volatility/swaption/swaptionconstantvol.hpp' namespace 'QuantLib' nogil:
    # this should really be constructors,
    # but cython can't disambiguate the constructors otherwise
    # floating reference date, floating market data
    ConstantSwaptionVolatility* ConstantSwaptionVolatility_ "new QuantLib::ConstantSwaptionVolatility" (
        Natural settlementDays,
        const Calendar& cal,
        BusinessDayConvention bdc,
        const Handle[Quote]& volatility,
        const DayCounter& dc,
        const VolatilityType type, # = ShiftedLognormal,
        const Real shift)# = 0.0)
        # fixed reference date, floating market data
    ConstantSwaptionVolatility* ConstantSwaptionVolatility__ "new QuantLib::ConstantSwaptionVolatility" (
        const Date& referenceDate,
        const Calendar& cal,
        BusinessDayConvention bdc,
        const Handle[Quote]& volatility,
        const DayCounter& dc,
        const VolatilityType type, # = ShiftedLognormal,
        const Real shift) # = 0.0)
    cdef cppclass ConstantSwaptionVolatility(SwaptionVolatilityStructure):
        # floating reference date, fixed market data
        ConstantSwaptionVolatility(Natural settlementDays,
                                   const Calendar& cal,
                                   BusinessDayConvention bdc,
                                   Volatility volatility,
                                   const DayCounter& dc,
                                   const VolatilityType type, # = ShiftedLognormal,
                                   const Real shift) # = 0.0)
        # fixed reference date, fixed market data
        ConstantSwaptionVolatility(const Date& referenceDate,
                                   const Calendar& cal,
                                   BusinessDayConvention bdc,
                                   Volatility volatility,
                                   const DayCounter& dc,
                                   const VolatilityType type, # = ShiftedLognormal,
                                   const Real shift) # = 0.0)

```

## Detailed Analysis

### Classes Defined

- `ConstantSwaptionVolatility`

## Keywords Extracted

3 keywords identified (see `_swaption_constant_vol.pxd_kw.md`)

## Related Files

**Imported modules:**

- `..volatilitytype`
- `._swaption_vol_structure`
- `BusinessDayConvention`
- `Calendar`
- `Date`
- `DayCounter`
- `Handle`
- `Natural`
- `Quote`
- `VolatilityType`
- `bool`
- `libcpp`
- `quantlib._quote`
- `quantlib.handle`
- `quantlib.time._calendar`

---
*Generated: 2025-11-18 08:04:21*
