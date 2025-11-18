# Documentation: _europeanoption.pxd

## File Metadata

- **Path:** `quantlib/instruments/_europeanoption.pxd`
- **Size:** 427 bytes (13 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 2
- Lines of code: 13

## Source Code

```cython
from .._payoffs cimport Payoff, StrikedTypePayoff
from ._vanillaoption cimport VanillaOption
from .._exercise cimport Exercise
from quantlib.handle cimport shared_ptr

cdef extern from 'ql/instruments/europeanoption.hpp' namespace 'QuantLib' nogil:

    cdef cppclass EuropeanOption(VanillaOption):
        EuropeanOption(
            shared_ptr[StrikedTypePayoff]& payoff,
            shared_ptr[Exercise]& exercise
        )

```

## Detailed Analysis

### Classes Defined

- `EuropeanOption`

## Keywords Extracted

3 keywords identified (see `_europeanoption.pxd_kw.md`)

## Related Files

**Imported modules:**

- `.._exercise`
- `.._payoffs`
- `._vanillaoption`
- `Exercise`
- `Payoff`
- `VanillaOption`
- `quantlib.handle`
- `shared_ptr`

---
*Generated: 2025-11-18 08:04:21*
