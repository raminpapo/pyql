# Documentation: _interpolated_zero_inflation_curve.pxd

## File Metadata

- **Path:** `quantlib/termstructures/inflation/_interpolated_zero_inflation_curve.pxd`
- **Size:** 1,194 bytes (26 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 2
- Lines of code: 26

## Source Code

```cython
include '../../types.pxi'

from libcpp.vector cimport vector
from libcpp cimport bool

from quantlib.termstructures._inflation_term_structure cimport ZeroInflationTermStructure
from quantlib.termstructures._yield_term_structure cimport YieldTermStructure
from quantlib.time._date cimport Date
from quantlib.time._daycounter cimport DayCounter
from quantlib.time._calendar cimport Calendar
from quantlib.time._period cimport Frequency, Period
from quantlib.handle cimport Handle, shared_ptr
from ._seasonality cimport Seasonality

cdef extern from 'ql/termstructures/inflation/interpolatedzeroinflationcurve.hpp' namespace 'QuantLib' nogil:
    cdef cppclass InterpolatedZeroInflationCurve[T](ZeroInflationTermStructure):
        InterpolatedZeroInflationCurve(const Date& referenceDate,
                                       vector[Date]& dates,
                                       vector[Rate]& rates,
                                       Frequency frequency,
                                       DayCounter dayCounter,
                                       shared_ptr[Seasonality] seasonality)
        vector[Date]& dates()
        vector[Real]& data()
        vector[Rate]& rates()

```

## Detailed Analysis

See source code above for implementation details.

## Keywords Extracted

3 keywords identified (see `_interpolated_zero_inflation_curve.pxd_kw.md`)

## Related Files

**Imported modules:**

- `._seasonality`
- `Calendar`
- `Date`
- `DayCounter`
- `Frequency`
- `Handle`
- `Seasonality`
- `YieldTermStructure`
- `ZeroInflationTermStructure`
- `bool`
- `libcpp`
- `libcpp.vector`
- `quantlib.handle`
- `quantlib.termstructures._inflation_term_structure`
- `quantlib.termstructures._yield_term_structure`

---
*Generated: 2025-11-18 08:04:21*
