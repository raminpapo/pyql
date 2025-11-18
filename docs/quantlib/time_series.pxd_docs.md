# Documentation: time_series.pxd

## File Metadata

- **Path:** `quantlib/time_series.pxd`
- **Size:** 121 bytes (7 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 2
- Lines of code: 7

## Source Code

```cython
include 'types.pxi'

cimport quantlib._time_series as _ts

cdef class TimeSeries:
    cdef _ts.TimeSeries[Real] _thisptr

```

## Detailed Analysis

### Classes Defined

- `TimeSeries`

## Keywords Extracted

3 keywords identified (see `time_series.pxd_kw.md`)

## Related Files

**Imported modules:**

- `quantlib._time_series`

---
*Generated: 2025-11-18 08:04:21*
