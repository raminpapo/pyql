# Documentation: _option.pxd

## File Metadata

- **Path:** `quantlib/_option.pxd`
- **Size:** 318 bytes (12 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 2
- Lines of code: 12

## Source Code

```cython
from ._instrument cimport Instrument
from ._exercise cimport Exercise
from ._payoffs cimport Payoff
from quantlib.handle cimport shared_ptr


cdef extern from 'ql/option.hpp' namespace 'QuantLib' nogil:

    cdef cppclass Option(Instrument):
        shared_ptr[Payoff] payoff()
        shared_ptr[Exercise] exercise()

```

## Detailed Analysis

### Classes Defined

- `Option`

## Keywords Extracted

3 keywords identified (see `_option.pxd_kw.md`)

## Related Files

**Imported modules:**

- `._exercise`
- `._instrument`
- `._payoffs`
- `Exercise`
- `Instrument`
- `Payoff`
- `quantlib.handle`
- `shared_ptr`

---
*Generated: 2025-11-18 08:04:21*
