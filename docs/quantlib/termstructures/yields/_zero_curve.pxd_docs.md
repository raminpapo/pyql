# Documentation: _zero_curve.pxd

## File Metadata

- **Path:** `quantlib/termstructures/yields/_zero_curve.pxd`
- **Size:** 1,199 bytes (29 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 2
- Lines of code: 29

## Source Code

```cython
from quantlib.types cimport Rate, Real, Time
from libcpp.vector cimport vector
from libcpp.pair cimport pair

from quantlib.termstructures._yield_term_structure cimport YieldTermStructure

from quantlib.compounding cimport Compounding
from quantlib.time._date cimport Date
from quantlib.time._daycounter cimport DayCounter
from quantlib.time._calendar cimport Calendar
from quantlib.time.frequency cimport Frequency

cdef extern from 'ql/termstructures/yield/zerocurve.hpp' namespace 'QuantLib' nogil:

     cdef cppclass InterpolatedZeroCurve[I](YieldTermStructure):
        InterpolatedZeroCurve(const vector[Date]& dates,
                              vector[Rate]& forwards,
                              const DayCounter& dayCounter,
                              const Calendar& cal, # = Calendar()
                              const I& interpolator,
                              Compounding compounding, # = Continuous,
                              Frequency frequency  # = Annual
        ) except +
        const vector[Time]& times()
        const vector[Real]& data()
        const vector[Rate]& zeroRates()
        const vector[Date]& dates()
        vector[pair[Date, Real]]& nodes()

```

## Detailed Analysis

See source code above for implementation details.

## Keywords Extracted

3 keywords identified (see `_zero_curve.pxd_kw.md`)

## Related Files

**Imported modules:**

- `Calendar`
- `Compounding`
- `Date`
- `DayCounter`
- `Frequency`
- `Rate`
- `YieldTermStructure`
- `libcpp.pair`
- `libcpp.vector`
- `pair`
- `quantlib.compounding`
- `quantlib.termstructures._yield_term_structure`
- `quantlib.time._calendar`
- `quantlib.time._date`
- `quantlib.time._daycounter`

---
*Generated: 2025-11-18 08:04:21*
