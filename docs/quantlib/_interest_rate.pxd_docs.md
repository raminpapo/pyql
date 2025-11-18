# Documentation: _interest_rate.pxd

## File Metadata

- **Path:** `quantlib/_interest_rate.pxd`
- **Size:** 1,509 bytes (47 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

"""
 Copyright (C) 2011, Enthought Inc
 Copyright (C) 2011, Patrick Henaff

 This program is distributed in the hope that it will be useful, but WITHOUT
 ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS
 FOR A PARTICULAR PURPOSE.  See the license for more details.
"""

**Code Statistics:**
- Classes: 2
- Functions/Methods: 3
- Lines of code: 47

## Source Code

```cython
"""
 Copyright (C) 2011, Enthought Inc
 Copyright (C) 2011, Patrick Henaff

 This program is distributed in the hope that it will be useful, but WITHOUT
 ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS
 FOR A PARTICULAR PURPOSE.  See the license for more details.
"""

include 'types.pxi'

from libcpp.string cimport string
from quantlib.time._daycounter cimport DayCounter
from quantlib.time._period cimport Frequency
from quantlib.compounding cimport Compounding

cdef extern from 'ql/interestrate.hpp' namespace 'QuantLib' nogil:

    cppclass InterestRate:
        InterestRate()
        InterestRate(InterestRate&)
        InterestRate(
            Rate r, DayCounter& dc, Compounding comp, Frequency freq
        ) except+

        Rate rate()
        DayCounter& dayCounter()
        Compounding compounding()
        Frequency frequency()

        DiscountFactor discountFactor(Time t)
        InterestRate impliedRate(Real compound,
                                 const DayCounter& resultDC,
                                 Compounding comp,
                                 Frequency freq,
                                 Time t)

        InterestRate equivalentRate(Compounding comp,
                                    Frequency freq,
                                    Time t)
        Real compoundFactor(Time t)

cdef extern from "<sstream>" namespace "std":
    cdef cppclass stringstream:
        stringstream& operator<<(InterestRate&)
        string str()

```

## Detailed Analysis

### Classes Defined

- `InterestRate`
- `stringstream`

## Keywords Extracted

12 keywords identified (see `_interest_rate.pxd_kw.md`)

## Related Files

**Imported modules:**

- `Compounding`
- `DayCounter`
- `Frequency`
- `libcpp.string`
- `quantlib.compounding`
- `quantlib.time._daycounter`
- `quantlib.time._period`
- `string`

---
*Generated: 2025-11-18 08:04:21*
