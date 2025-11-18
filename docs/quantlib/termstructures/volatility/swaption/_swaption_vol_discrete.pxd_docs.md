# Documentation: _swaption_vol_discrete.pxd

## File Metadata

- **Path:** `quantlib/termstructures/volatility/swaption/_swaption_vol_discrete.pxd`
- **Size:** 1,655 bytes (40 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 2
- Lines of code: 40

## Source Code

```cython
include '../../../types.pxi'

from libcpp.vector cimport vector
from quantlib.time._date cimport Date, Period
from quantlib.time._calendar cimport Calendar
from quantlib.time._daycounter cimport DayCounter
from quantlib.time.businessdayconvention cimport BusinessDayConvention
from quantlib.termstructures.volatility.swaption._swaption_vol_structure \
    cimport SwaptionVolatilityStructure

cdef extern from 'ql/termstructures/volatility/swaption/swaptionvoldiscrete.hpp' namespace 'QuantLib':
    cdef cppclass SwaptionVolatilityDiscrete(SwaptionVolatilityStructure):
        # floating reference date, floating market data
        SwaptionVolatilityDiscrete(
            const vector[Period]& optionTenors,
            const vector[Period]& swapTenors,
            Natural settlementDays,
            const Calendar& cal,
            BusinessDayConvention bdc,
            const DayCounter& dc)
        SwaptionVolatilityDiscrete(
            const vector[Period]& optionTenors,
            const vector[Period]& swapTenors,
            const Date& referenceDate,
            const Calendar& cal,
            BusinessDayConvention bdc,
            const DayCounter& dc)
        SwaptionVolatilityDiscrete(
            const vector[Date]& optionDate,
            const vector[Date]& swapDate,
            const Date& referenceDate,
            const Calendar& cal,
            BusinessDayConvention bdc,
            const DayCounter& dc)
        const vector[Period]& optionTenors()
        const vector[Date]& optionDates()
        const vector[Time]& optionTimes()
        const vector[Period]& swapTenors()
        const vector[Time]& swapLengths()

```

## Detailed Analysis

### Classes Defined

- `SwaptionVolatilityDiscrete`

## Keywords Extracted

3 keywords identified (see `_swaption_vol_discrete.pxd_kw.md`)

## Related Files

**Imported modules:**

- `BusinessDayConvention`
- `Calendar`
- `Date`
- `DayCounter`
- `SwaptionVolatilityStructure`
- `libcpp.vector`
- `quantlib.termstructures.volatility.swaption._swaption_vol_structure`
- `quantlib.time._calendar`
- `quantlib.time._date`
- `quantlib.time._daycounter`
- `quantlib.time.businessdayconvention`
- `vector`

---
*Generated: 2025-11-18 08:04:21*
