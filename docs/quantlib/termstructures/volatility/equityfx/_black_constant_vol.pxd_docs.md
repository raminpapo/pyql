# Documentation: _black_constant_vol.pxd

## File Metadata

- **Path:** `quantlib/termstructures/volatility/equityfx/_black_constant_vol.pxd`
- **Size:** 1,264 bytes (28 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 2
- Lines of code: 28

## Source Code

```cython
include '../../../types.pxi'
from quantlib.handle cimport Handle
from quantlib._quote cimport Quote
from quantlib.time._date cimport Date
from quantlib.time._calendar cimport Calendar
from quantlib.time._daycounter cimport DayCounter
from ._black_vol_term_structure cimport BlackVolatilityTermStructure

cdef extern from 'ql/termstructures/volatility/equityfx/blackconstantvol.hpp' namespace 'QuantLib':

    cdef cppclass BlackConstantVol(BlackVolatilityTermStructure):
        BlackConstantVol(Date& referenceDate,
                         Calendar& calendar,
                         Volatility volatility,
                         DayCounter& dayCounter)
        BlackConstantVol(const Date& referenceDate,
                         const Calendar&,
                         const Handle[Quote]& volatility,
                         const DayCounter& dayCounter)
        BlackConstantVol(Natural settlementDays,
                         const Calendar&,
                         Volatility volatility,
                         const DayCounter& dayCounter)
        BlackConstantVol(Natural settlementDays,
                         const Calendar&,
                         const Handle[Quote]& volatility,
                         const DayCounter& dayCounter)

```

## Detailed Analysis

### Classes Defined

- `BlackConstantVol`

## Keywords Extracted

3 keywords identified (see `_black_constant_vol.pxd_kw.md`)

## Related Files

**Imported modules:**

- `._black_vol_term_structure`
- `BlackVolatilityTermStructure`
- `Calendar`
- `Date`
- `DayCounter`
- `Handle`
- `Quote`
- `quantlib._quote`
- `quantlib.handle`
- `quantlib.time._calendar`
- `quantlib.time._date`
- `quantlib.time._daycounter`

---
*Generated: 2025-11-18 08:04:21*
