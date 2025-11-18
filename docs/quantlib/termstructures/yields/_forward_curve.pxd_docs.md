# Documentation: _forward_curve.pxd

## File Metadata

- **Path:** `quantlib/termstructures/yields/_forward_curve.pxd`
- **Size:** 938 bytes (24 lines)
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
from quantlib.types cimport Rate, Real, Time
from libcpp.vector cimport vector
from libcpp.pair cimport pair

from quantlib.termstructures._yield_term_structure cimport YieldTermStructure

from quantlib.time._date cimport Date
from quantlib.time._daycounter cimport DayCounter
from quantlib.time._calendar cimport Calendar

cdef extern from 'ql/termstructures/yield/forwardcurve.hpp' namespace 'QuantLib' nogil:

    cdef cppclass InterpolatedForwardCurve[I](YieldTermStructure):
        InterpolatedForwardCurve(const vector[Date]& dates,
                                  vector[Rate]& forwards,
                                  const DayCounter& dayCounter,
                                  const Calendar& cal # = Calendar()
        ) except +
        const vector[Time]& times()
        const vector[Real]& data()
        const vector[Rate]& forwards()
        const vector[Date]& dates()
        vector[pair[Date, Real]]& nodes()

```

## Detailed Analysis

See source code above for implementation details.

## Keywords Extracted

3 keywords identified (see `_forward_curve.pxd_kw.md`)

## Related Files

**Imported modules:**

- `Calendar`
- `Date`
- `DayCounter`
- `Rate`
- `YieldTermStructure`
- `libcpp.pair`
- `libcpp.vector`
- `pair`
- `quantlib.termstructures._yield_term_structure`
- `quantlib.time._calendar`
- `quantlib.time._date`
- `quantlib.time._daycounter`
- `quantlib.types`
- `vector`

---
*Generated: 2025-11-18 08:04:21*
