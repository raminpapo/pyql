# Documentation: _interpolated_hazardrate_curve.pxd

## File Metadata

- **Path:** `quantlib/termstructures/credit/_interpolated_hazardrate_curve.pxd`
- **Size:** 912 bytes (24 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 2
- Lines of code: 24

## Source Code

```cython
include '../../types.pxi'

from libcpp.vector cimport vector

from quantlib.termstructures._default_term_structure cimport (
    DefaultProbabilityTermStructure )

from quantlib.time._date cimport Date
from quantlib.time._daycounter cimport DayCounter
from quantlib.time._calendar cimport Calendar

cdef extern from 'ql/termstructures/credit/interpolatedhazardratecurve.hpp' namespace 'QuantLib':

    cdef cppclass InterpolatedHazardRateCurve[T](DefaultProbabilityTermStructure):
        InterpolatedHazardRateCurve(const vector[Date]& dates,
                                    vector[Rate]& hazardRates,
                                    const DayCounter& dayCounter,
                                    const Calendar& cal # = Calendar()
        ) except +
        const vector[Time]& times()
        const vector[Real]& data()
        const vector[Rate]& hazardRates()
        const vector[Date]& dates()

```

## Detailed Analysis

See source code above for implementation details.

## Keywords Extracted

3 keywords identified (see `_interpolated_hazardrate_curve.pxd_kw.md`)

## Related Files

**Imported modules:**

- `Calendar`
- `Date`
- `DayCounter`
- `libcpp.vector`
- `quantlib.termstructures._default_term_structure`
- `quantlib.time._calendar`
- `quantlib.time._date`
- `quantlib.time._daycounter`
- `vector`

---
*Generated: 2025-11-18 08:04:21*
