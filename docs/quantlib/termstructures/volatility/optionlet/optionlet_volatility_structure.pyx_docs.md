# Documentation: optionlet_volatility_structure.pyx

## File Metadata

- **Path:** `quantlib/termstructures/volatility/optionlet/optionlet_volatility_structure.pyx`
- **Size:** 902 bytes (33 lines)
- **Language:** cython
- **Extension:** `.pyx`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 2
- Functions/Methods: 3
- Lines of code: 33

## Source Code

```cython
from cython.operator cimport dereference as deref
from . cimport _optionlet_volatility_structure as _ov

from quantlib.time._calendar cimport BusinessDayConvention
from quantlib.time.calendar cimport Calendar
from quantlib.time.date cimport Date
from quantlib.time.daycounter cimport DayCounter


cdef class OptionletVolatilityStructure:
    pass


cdef class ConstantOptionletVolatility(OptionletVolatilityStructure):

    def __init__(self,
        int settlement_days,
        Calendar calendar,
        BusinessDayConvention bdc,
        double volatility,
        DayCounter daycounter
    ):

        self._thisptr = shared_ptr[_ov.OptionletVolatilityStructure](
            new _ov.ConstantOptionletVolatility(
                settlement_days,
                calendar._thisptr,
                bdc,
                volatility,
                deref(daycounter._thisptr)
            )
        )

```

## Detailed Analysis

### Classes Defined

- `OptionletVolatilityStructure`
- `ConstantOptionletVolatility`

### Functions/Methods

- `__init__()`

## Keywords Extracted

4 keywords identified (see `optionlet_volatility_structure.pyx_kw.md`)

## Related Files

**Imported modules:**

- `.`
- `BusinessDayConvention`
- `Calendar`
- `Date`
- `DayCounter`
- `_optionlet_volatility_structure`
- `cython.operator`
- `dereference`
- `quantlib.time._calendar`
- `quantlib.time.calendar`
- `quantlib.time.date`
- `quantlib.time.daycounter`

---
*Generated: 2025-11-18 08:04:21*
