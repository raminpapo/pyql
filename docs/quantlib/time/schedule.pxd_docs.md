# Documentation: schedule.pxd

## File Metadata

- **Path:** `quantlib/time/schedule.pxd`
- **Size:** 104 bytes (5 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 2
- Lines of code: 5

## Source Code

```cython
cimport quantlib.time._schedule as _schedule

cdef class Schedule:
    cdef _schedule.Schedule _thisptr

```

## Detailed Analysis

### Classes Defined

- `Schedule`

## Keywords Extracted

3 keywords identified (see `schedule.pxd_kw.md`)

## Related Files

**Imported modules:**

- `quantlib.time._schedule`

---
*Generated: 2025-11-18 08:04:21*
