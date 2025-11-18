# Documentation: _default_term_structure.pxd

## File Metadata

- **Path:** `quantlib/termstructures/_default_term_structure.pxd`
- **Size:** 1,053 bytes (28 lines)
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
- Classes: 1
- Functions/Methods: 2
- Lines of code: 28

## Source Code

```cython
"""
 Copyright (C) 2011, Enthought Inc
 Copyright (C) 2011, Patrick Henaff

 This program is distributed in the hope that it will be useful, but WITHOUT
 ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS
 FOR A PARTICULAR PURPOSE.  See the license for more details.
"""

from quantlib.types cimport Probability, Rate, Time
from libcpp cimport bool
from libcpp.vector cimport vector
from quantlib.time._date cimport Date

cdef extern from 'ql/termstructures/defaulttermstructure.hpp' namespace 'QuantLib' nogil:

    cdef cppclass DefaultProbabilityTermStructure:
        DefaultProbabilityTermStructure()

        Probability survivalProbability(const Date& d, bool extrapolate) except + # = false
        Probability survivalProbability(Time t, bool extrapolate) except + # = false
        Rate hazardRate(const Date&d, bool extrapolate # = false
        ) except +
        Rate hazardRate(Time t, bool extrapolate # = false
        ) except +
        const vector[Time]& jumpTimes()
        const vector[Date]& jumpDates()

```

## Detailed Analysis

### Classes Defined

- `DefaultProbabilityTermStructure`

## Keywords Extracted

11 keywords identified (see `_default_term_structure.pxd_kw.md`)

## Related Files

**Imported modules:**

- `Date`
- `Probability`
- `bool`
- `libcpp`
- `libcpp.vector`
- `quantlib.time._date`
- `quantlib.types`
- `vector`

---
*Generated: 2025-11-18 08:04:21*
