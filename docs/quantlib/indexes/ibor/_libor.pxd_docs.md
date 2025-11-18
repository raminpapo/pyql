# Documentation: _libor.pxd

## File Metadata

- **Path:** `quantlib/indexes/ibor/_libor.pxd`
- **Size:** 1,158 bytes (34 lines)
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
- Lines of code: 34

## Source Code

```cython
"""
 Copyright (C) 2011, Enthought Inc
 Copyright (C) 2011, Patrick Henaff

 This program is distributed in the hope that it will be useful, but WITHOUT
 ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS
 FOR A PARTICULAR PURPOSE.  See the license for more details.
"""

include '../../types.pxi'
from libcpp.string cimport string

from quantlib.handle cimport Handle
cimport quantlib.termstructures._yield_term_structure as _yts
from quantlib.currency._currency cimport Currency
from quantlib.indexes._ibor_index cimport IborIndex
from quantlib.time._calendar cimport Calendar
from quantlib.time._daycounter cimport DayCounter
from quantlib.time._period cimport Period


cdef extern from 'ql/indexes/ibor/libor.hpp' namespace 'QuantLib':

    cdef cppclass Libor(IborIndex):
        Libor()
        Libor(string& familyName,
                  Period& tenor,
                  Natural settlementDays,
                  Currency& currency,
                  Calendar& finencialCenterCalendar,
                  DayCounter& dayCounter,
                  Handle[_yts.YieldTermStructure]& h) except +
        Calendar jointCalendar()

```

## Detailed Analysis

### Classes Defined

- `Libor`

## Keywords Extracted

11 keywords identified (see `_libor.pxd_kw.md`)

## Related Files

**Imported modules:**

- `Calendar`
- `Currency`
- `DayCounter`
- `Handle`
- `IborIndex`
- `Period`
- `libcpp.string`
- `quantlib.currency._currency`
- `quantlib.handle`
- `quantlib.indexes._ibor_index`
- `quantlib.termstructures._yield_term_structure`
- `quantlib.time._calendar`
- `quantlib.time._daycounter`
- `quantlib.time._period`
- `string`

---
*Generated: 2025-11-18 08:04:21*
