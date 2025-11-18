# Documentation: types.pxd

## File Metadata

- **Path:** `quantlib/types.pxd`
- **Size:** 738 bytes (24 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 0
- Functions/Methods: 14
- Lines of code: 24

## Source Code

```cython
#
# Copyright (C) 2011, Enthought Inc
# Copyright (C) 2011, Patrick Henaff
#
# This program is distributed in the hope that it will be useful, but WITHOUT
# ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS
# FOR A PARTICULAR PURPOSE.  See the license for more details.
#

cdef extern from 'ql/types.hpp' namespace 'QuantLib' nogil:
    ctypedef int Integer
    ctypedef long BigInteger
    ctypedef unsigned int Natural
    ctypedef unsigned long BigNatural
    ctypedef double Real
    ctypedef double Decimal
    ctypedef size_t Size
    ctypedef double Time
    ctypedef double Rate
    ctypedef double Spread
    ctypedef double Volatility
    ctypedef double DiscountFactor
    ctypedef Real Probability

```

## Detailed Analysis

See source code above for implementation details.

## Keywords Extracted

15 keywords identified (see `types.pxd_kw.md`)

## Related Files

*(No explicit imports/includes found)*

---
*Generated: 2025-11-18 08:04:21*
