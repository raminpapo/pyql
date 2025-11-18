# Documentation: _vanillaswap.pxd

## File Metadata

- **Path:** `quantlib/instruments/_vanillaswap.pxd`
- **Size:** 1,303 bytes (33 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

"""
 Copyright (C) 2013, Enthought Inc
 Copyright (C) 2013, Patrick Henaff

 This program is distributed in the hope that it will be useful, but WITHOUT
 ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS
 FOR A PARTICULAR PURPOSE.  See the license for more details.
"""

**Code Statistics:**
- Classes: 1
- Functions/Methods: 2
- Lines of code: 33

## Source Code

```cython
"""
 Copyright (C) 2013, Enthought Inc
 Copyright (C) 2013, Patrick Henaff

 This program is distributed in the hope that it will be useful, but WITHOUT
 ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS
 FOR A PARTICULAR PURPOSE.  See the license for more details.
"""

from quantlib.types cimport Rate, Real, Spread

from quantlib.handle cimport shared_ptr, optional
from quantlib.time._calendar cimport BusinessDayConvention, Calendar
from quantlib.time._date cimport Date
from quantlib.time._daycounter cimport DayCounter
from quantlib.time._schedule cimport Schedule
from ._fixedvsfloatingswap cimport FixedVsFloatingSwap
from .swap cimport Type
from quantlib.indexes._ibor_index cimport IborIndex

cdef extern from 'ql/instruments/vanillaswap.hpp' namespace 'QuantLib':
    cdef cppclass VanillaSwap(FixedVsFloatingSwap):
        VanillaSwap(Type type,
                    Real nominal,
                    Schedule& fixedSchedule,
                    Rate fixedRate,
                    DayCounter& fixedDayCount,
                    Schedule& floatSchedule,
                    shared_ptr[IborIndex] iborIndex,
                    Spread spread,
                    DayCounter& floatingDayCount,
                    optional[BusinessDayConvention] paymentConvention)

```

## Detailed Analysis

### Classes Defined

- `VanillaSwap`

## Keywords Extracted

11 keywords identified (see `_vanillaswap.pxd_kw.md`)

## Related Files

**Imported modules:**

- `._fixedvsfloatingswap`
- `.swap`
- `BusinessDayConvention`
- `Date`
- `DayCounter`
- `FixedVsFloatingSwap`
- `IborIndex`
- `Rate`
- `Schedule`
- `Type`
- `quantlib.handle`
- `quantlib.indexes._ibor_index`
- `quantlib.time._calendar`
- `quantlib.time._date`
- `quantlib.time._daycounter`

---
*Generated: 2025-11-18 08:04:21*
