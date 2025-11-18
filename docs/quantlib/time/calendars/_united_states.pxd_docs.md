# Documentation: _united_states.pxd

## File Metadata

- **Path:** `quantlib/time/calendars/_united_states.pxd`
- **Size:** 236 bytes (8 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 2
- Lines of code: 8

## Source Code

```cython
from quantlib.time._calendar cimport Calendar

cdef extern from 'ql/time/calendars/unitedstates.hpp' namespace 'QuantLib':
    cdef cppclass UnitedStates(Calendar):
        enum Market:
            pass
        UnitedStates(Market mkt)

```

## Detailed Analysis

### Classes Defined

- `UnitedStates`

## Keywords Extracted

3 keywords identified (see `_united_states.pxd_kw.md`)

## Related Files

**Imported modules:**

- `Calendar`
- `quantlib.time._calendar`

---
*Generated: 2025-11-18 08:04:21*
