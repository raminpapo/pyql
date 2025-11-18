# Documentation: _swaption_vol_matrix.pxd

## File Metadata

- **Path:** `quantlib/termstructures/volatility/swaption/_swaption_vol_matrix.pxd`
- **Size:** 3,810 bytes (73 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 2
- Lines of code: 73

## Source Code

```cython
include '../../../types.pxi'

from libcpp.vector cimport vector
from libcpp cimport bool

from quantlib.time._date cimport Date, Period
from quantlib.time._calendar cimport Calendar
from quantlib.time._daycounter cimport DayCounter
from quantlib.time.businessdayconvention cimport BusinessDayConvention
from quantlib.handle cimport shared_ptr, Handle
from quantlib._quote cimport Quote
from ._swaption_vol_structure cimport SwaptionVolatilityStructure
from ..volatilitytype cimport VolatilityType
from quantlib.math._matrix cimport Matrix

cdef extern from 'ql/termstructures/volatility/swaption/swaptionvolmatrix.hpp' namespace 'QuantLib':
    cdef cppclass SwaptionVolatilityMatrix(SwaptionVolatilityStructure):
        # floating reference date, floating market data
        SwaptionVolatilityMatrix(
                    const Calendar& calendar,
                    BusinessDayConvention bdc,
                    const vector[Period]& optionTenors,
                    const vector[Period]& swapTenors,
                    const vector[vector[Handle[Quote]]]& vols,
                    const DayCounter& dayCounter,
                    const bool flatExtrapolation, # = false,
                    VolatilityType type, # = ShiftedLognormal,
                    vector[vector[Real]]& shifts) except +#= vector[vector[Real]]());
        # fixed reference date, floating market data
        SwaptionVolatilityMatrix(
                    const Date& referenceDate,
                    const Calendar& calendar,
                    BusinessDayConvention bdc,
                    const vector[Period]& optionTenors,
                    const vector[Period]& swapTenors,
                    const vector[vector[Handle[Quote]]]& vols,
                    const DayCounter& dayCounter,
                    const bool flatExtrapolation, # = false,
                    VolatilityType type, # = ShiftedLognormal,
                    vector[vector[Real]]& shifts) except +# = vector[vector[Real]]());
        # floating reference date, fixed market data
        SwaptionVolatilityMatrix(
                    const Calendar& calendar,
                    BusinessDayConvention bdc,
                    const vector[Period]& optionTenors,
                    const vector[Period]& swapTenors,
                    const Matrix& volatilities,
                    const DayCounter& dayCounter,
                    const bool flatExtrapolation, # = false,
                    const VolatilityType type, # = ShiftedLognormal,
                    const Matrix& shifts) except +#= Matrix())
        # fixed reference date, fixed market data
        SwaptionVolatilityMatrix(
                    const Date& referenceDate,
                    const Calendar& calendar,
                    BusinessDayConvention bdc,
                    const vector[Period]& optionTenors,
                    const vector[Period]& swapTenors,
                    const Matrix& volatilities,
                    const DayCounter& dayCounter,
                    const bool flatExtrapolation, #= false,
                    VolatilityType type, # = ShiftedLognormal,
                    const Matrix& shifts) except +#= Matrix());
        # fixed reference date and fixed market data, option dates
        SwaptionVolatilityMatrix(const Date& referenceDate,
                                 const vector[Date]& optionDates,
                                 const vector[Period]& swapTenors,
                                 const Matrix& volatilities,
                                 const DayCounter& dayCounter,
                                 const bool flatExtrapolation, # = false,
                                 const VolatilityType type, # = ShiftedLognormal,
                                 const Matrix& shifts) except + # = Matrix());

```

## Detailed Analysis

### Classes Defined

- `SwaptionVolatilityMatrix`

## Keywords Extracted

3 keywords identified (see `_swaption_vol_matrix.pxd_kw.md`)

## Related Files

**Imported modules:**

- `..volatilitytype`
- `._swaption_vol_structure`
- `BusinessDayConvention`
- `Calendar`
- `Date`
- `DayCounter`
- `Matrix`
- `Quote`
- `SwaptionVolatilityStructure`
- `VolatilityType`
- `bool`
- `libcpp`
- `libcpp.vector`
- `quantlib._quote`
- `quantlib.handle`

---
*Generated: 2025-11-18 08:04:21*
