# Documentation: time_grid.pxd

## File Metadata

- **Path:** `quantlib/time_grid.pxd`
- **Size:** 86 bytes (5 lines)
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
from . cimport _time_grid as _tg

cdef class TimeGrid:
    cdef _tg.TimeGrid _thisptr

```

## Detailed Analysis

### Classes Defined

- `TimeGrid`

## Keywords Extracted

3 keywords identified (see `time_grid.pxd_kw.md`)

## Related Files

**Imported modules:**

- `.`
- `_time_grid`

---
*Generated: 2025-11-18 08:04:21*
