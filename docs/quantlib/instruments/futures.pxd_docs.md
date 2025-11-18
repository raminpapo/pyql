# Documentation: futures.pxd

## File Metadata

- **Path:** `quantlib/instruments/futures.pxd`
- **Size:** 613 bytes (21 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

        """Futures types enumeration

        These conventions specify the kind of futures types

        Attributes
        ----------
        IMM
           Chicago Mercantile International Money Market, i.e
           third Wednesday of March, June, September, December
        ASX
           Australian Security Exchange, i.e. second Friday
           of March, June, September, December
        Custom
           Other rules
        """

**Code Statistics:**
- Classes: 0
- Functions/Methods: 2
- Lines of code: 21

## Source Code

```cython
cdef extern from 'ql/instruments/futures.hpp' namespace 'QuantLib::Futures':
    cpdef enum FuturesType "QuantLib::Futures::Type":
        """Futures types enumeration

        These conventions specify the kind of futures types

        Attributes
        ----------
        IMM
           Chicago Mercantile International Money Market, i.e
           third Wednesday of March, June, September, December
        ASX
           Australian Security Exchange, i.e. second Friday
           of March, June, September, December
        Custom
           Other rules
        """
        IMM
        ASX
        Custom

```

## Detailed Analysis

See source code above for implementation details.

## Keywords Extracted

4 keywords identified (see `futures.pxd_kw.md`)

## Related Files

*(No explicit imports/includes found)*

---
*Generated: 2025-11-18 08:04:21*
