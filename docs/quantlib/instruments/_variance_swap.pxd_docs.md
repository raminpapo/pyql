# Documentation: _variance_swap.pxd

## File Metadata

- **Path:** `quantlib/instruments/_variance_swap.pxd`
- **Size:** 828 bytes (32 lines)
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
from .._instrument cimport Instrument
from quantlib.time._date cimport Date
from libcpp cimport bool

include '../types.pxi'

# Variance swap
# warning This class does not manage seasoned variance swaps.
# ingroup instruments

cdef extern from 'ql/position.hpp' namespace 'QuantLib::Position':
    cdef enum Type:
        Long,
        Short

cdef extern from 'ql/instruments/varianceswap.hpp' namespace 'QuantLib':

    cdef cppclass VarianceSwap(Instrument):

        VarianceSwap(Type position,
                     Real strike,
                     Real notional,
                     Date& startDate,
                     Date& maturityDate) except +
        bool isExpired()
        Real strike()
        Type position()
        Date startDate()
        Date maturityDate()
        Real notional()
        Real variance()

```

## Detailed Analysis

### Classes Defined

- `VarianceSwap`

## Keywords Extracted

5 keywords identified (see `_variance_swap.pxd_kw.md`)

## Related Files

**Imported modules:**

- `.._instrument`
- `Date`
- `Instrument`
- `bool`
- `libcpp`
- `quantlib.time._date`

---
*Generated: 2025-11-18 08:04:21*
