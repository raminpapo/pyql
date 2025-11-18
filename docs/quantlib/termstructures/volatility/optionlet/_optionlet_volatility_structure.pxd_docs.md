# Documentation: _optionlet_volatility_structure.pxd

## File Metadata

- **Path:** `quantlib/termstructures/volatility/optionlet/_optionlet_volatility_structure.pxd`
- **Size:** 1,398 bytes (32 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 2
- Functions/Methods: 4
- Lines of code: 32

## Source Code

```cython
include '../../../types.pxi'

from quantlib.time._calendar cimport Calendar, BusinessDayConvention
from quantlib.time._date cimport Date
from quantlib.time._daycounter cimport DayCounter
from quantlib.termstructures._vol_term_structure cimport VolatilityTermStructure

cdef extern from 'ql/termstructures/volatility/optionlet/optionletvolatilitystructure.hpp' namespace 'QuantLib':

    cdef cppclass OptionletVolatilityStructure(VolatilityTermStructure):
        OptionletVolatilityStructure() except +
        OptionletVolatilityStructure(
            Calendar& cal,
            BusinessDayConvention bdc,
            DayCounter& dc
        ) except +

cdef extern from 'ql/termstructures/volatility/optionlet/constantoptionletvol.hpp' namespace 'QuantLib':

    cdef cppclass ConstantOptionletVolatility(OptionletVolatilityStructure):
        ConstantOptionletVolatility() except +
        ConstantOptionletVolatility(Date& referenceDate,
                         Calendar& cal,
                         BusinessDayConvention bdc,
                         Volatility volatility,
                         DayCounter& dayCounter) except +
        ConstantOptionletVolatility(Natural settlementDays,
                         Calendar& cal,
                         BusinessDayConvention bdc,
                         Volatility volatility,
                         DayCounter& dayCounter) except +

```

## Detailed Analysis

### Classes Defined

- `OptionletVolatilityStructure`
- `ConstantOptionletVolatility`

## Keywords Extracted

4 keywords identified (see `_optionlet_volatility_structure.pxd_kw.md`)

## Related Files

**Imported modules:**

- `Calendar`
- `Date`
- `DayCounter`
- `VolatilityTermStructure`
- `quantlib.termstructures._vol_term_structure`
- `quantlib.time._calendar`
- `quantlib.time._date`
- `quantlib.time._daycounter`

---
*Generated: 2025-11-18 08:04:21*
