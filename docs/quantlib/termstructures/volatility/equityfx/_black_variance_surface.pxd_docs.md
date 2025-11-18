# Documentation: _black_variance_surface.pxd

## File Metadata

- **Path:** `quantlib/termstructures/volatility/equityfx/_black_variance_surface.pxd`
- **Size:** 1,261 bytes (36 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 2
- Lines of code: 36

## Source Code

```cython
from quantlib.types cimport Real

from libcpp.vector cimport vector

from quantlib.time._date cimport Date
from quantlib.time._calendar cimport Calendar
from quantlib.time._daycounter cimport DayCounter
from quantlib.math._matrix cimport Matrix
from ._black_vol_term_structure cimport BlackVarianceTermStructure


cdef extern from 'ql/termstructures/volatility/equityfx/blackvariancesurface.hpp' namespace 'QuantLib':

    cdef cppclass BlackVarianceSurface(BlackVarianceTermStructure):
        enum Extrapolation:
            pass
        BlackVarianceSurface(Date& referenceDate,
                             Calendar& cal,
                             vector[Date]& dates,
                             vector[Real]& strikes,
                             Matrix& blackVolMatrix,
                             DayCounter& dayCounter,
                             Extrapolation lowerExtrapolation,
                             Extrapolation upperExtrapolation,
                             ) except +

        DayCounter dayCounter()
        Date maxDate()

        # VolatilityTermStructure interface
        Real minStrike()
        Real maxStrike()
        #
        # Modifiers
        void setInterpolation[Interpolator](Interpolator& i) # = Interpolator()

```

## Detailed Analysis

### Classes Defined

- `BlackVarianceSurface`

## Keywords Extracted

3 keywords identified (see `_black_variance_surface.pxd_kw.md`)

## Related Files

**Imported modules:**

- `._black_vol_term_structure`
- `BlackVarianceTermStructure`
- `Calendar`
- `Date`
- `DayCounter`
- `Matrix`
- `Real`
- `libcpp.vector`
- `quantlib.math._matrix`
- `quantlib.time._calendar`
- `quantlib.time._date`
- `quantlib.time._daycounter`
- `quantlib.types`
- `vector`

---
*Generated: 2025-11-18 08:04:21*
