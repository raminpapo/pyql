# Documentation: _piecewise_zero_inflation_curve.pxd

## File Metadata

- **Path:** `quantlib/termstructures/inflation/_piecewise_zero_inflation_curve.pxd`
- **Size:** 1,079 bytes (20 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 2
- Lines of code: 20

## Source Code

```cython
from quantlib.types cimport Real
from libcpp.vector cimport vector
from quantlib.handle cimport shared_ptr
from quantlib.time._date cimport Date
from quantlib.time._period cimport Frequency
from quantlib.time._daycounter cimport DayCounter
from ._interpolated_zero_inflation_curve cimport InterpolatedZeroInflationCurve
from ._seasonality cimport Seasonality
from .inflation_traits cimport ZeroInflationTraits

cdef extern from 'ql/termstructures/inflation/piecewisezeroinflationcurve.hpp' namespace 'QuantLib' nogil:
    cdef cppclass PiecewiseZeroInflationCurve[T](InterpolatedZeroInflationCurve[T]):
        PiecewiseZeroInflationCurve(const Date& referenceDate,
                                    Date baseDate,
                                    Frequency frequency,
                                    const DayCounter& dayCounter,
                                    const vector[shared_ptr[ZeroInflationTraits.helper]]& instruments,
                                    shared_ptr[Seasonality] seasonality,
                                    Real accuracy) #= 1.0e-12,

```

## Detailed Analysis

See source code above for implementation details.

## Keywords Extracted

3 keywords identified (see `_piecewise_zero_inflation_curve.pxd_kw.md`)

## Related Files

**Imported modules:**

- `._interpolated_zero_inflation_curve`
- `._seasonality`
- `.inflation_traits`
- `Date`
- `DayCounter`
- `Frequency`
- `InterpolatedZeroInflationCurve`
- `Real`
- `Seasonality`
- `ZeroInflationTraits`
- `libcpp.vector`
- `quantlib.handle`
- `quantlib.time._date`
- `quantlib.time._daycounter`
- `quantlib.time._period`

---
*Generated: 2025-11-18 08:04:21*
