# Documentation: helpers.pxd

## File Metadata

- **Path:** `quantlib/termstructures/helpers.pxd`
- **Size:** 214 bytes (6 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 0
- Functions/Methods: 2
- Lines of code: 6

## Source Code

```cython
cdef extern from 'ql/termstructures/bootstraphelper.hpp' namespace 'QuantLib::Pillar':
    cpdef enum Pillar "QuantLib::Pillar::Choice":
            MaturityDate
            LastRelevantDate
            CustomDate

```

## Detailed Analysis

See source code above for implementation details.

## Keywords Extracted

2 keywords identified (see `helpers.pxd_kw.md`)

## Related Files

*(No explicit imports/includes found)*

---
*Generated: 2025-11-18 08:04:21*
