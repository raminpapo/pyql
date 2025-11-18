# Documentation: _local_vol_term_structure.pxd

## File Metadata

- **Path:** `quantlib/termstructures/volatility/equityfx/_local_vol_term_structure.pxd`
- **Size:** 1,868 bytes (39 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 2
- Lines of code: 39

## Source Code

```cython
from quantlib.types cimport Natural, Real, Time, Volatility
from libcpp cimport bool

from quantlib.time._date cimport Date
from quantlib.time._daycounter cimport DayCounter
from quantlib.time._calendar cimport Calendar
from ..._vol_term_structure cimport VolatilityTermStructure
from quantlib.time.businessdayconvention cimport BusinessDayConvention
cdef extern from 'ql/termstructures/volatility/equityfx/localvoltermstructure.hpp' namespace 'QuantLib' nogil:

    cdef cppclass LocalVolTermStructure(VolatilityTermStructure):
        # Constructors
        #    See the TermStructure documentation for issues regarding
        #    constructors.
        #
        # default constructor
        # warning term structures initialized by means of this
        #     constructor must manage their own reference date
        #     by overriding the referenceDate() method.
        LocalVolTermStructure(BusinessDayConvention bdc, #= Following,
                              DayCounter& dc)
        # initialize with a fixed reference date
        LocalVolTermStructure(Date& referenceDate,
                              Calendar& cal, #= Calendar(),
                              BusinessDayConvention bdc, #= Following,
                              DayCounter& dc)
        # calculate the reference date based on the global evaluation date
        LocalVolTermStructure(Natural settlementDays,
                              Calendar& cal,
                              BusinessDayConvention bdc, #= Following,
                              DayCounter& dc)

        Volatility localVol(const Date& d,
                            Real underlyingLevel,
                            bool extrapolate) const # = false) const
        Volatility localVol(Time t,
                            Real underlyingLevel,
                            bool extrapolate) # = false) const

```

## Detailed Analysis

### Classes Defined

- `LocalVolTermStructure`

## Keywords Extracted

3 keywords identified (see `_local_vol_term_structure.pxd_kw.md`)

## Related Files

**Imported modules:**

- `..._vol_term_structure`
- `BusinessDayConvention`
- `Calendar`
- `Date`
- `DayCounter`
- `Natural`
- `VolatilityTermStructure`
- `bool`
- `libcpp`
- `quantlib.time._calendar`
- `quantlib.time._date`
- `quantlib.time._daycounter`
- `quantlib.time.businessdayconvention`
- `quantlib.types`

---
*Generated: 2025-11-18 08:04:21*
