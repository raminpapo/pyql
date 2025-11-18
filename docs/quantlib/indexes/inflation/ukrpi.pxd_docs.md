# Documentation: ukrpi.pxd

## File Metadata

- **Path:** `quantlib/indexes/inflation/ukrpi.pxd`
- **Size:** 113 bytes (5 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 1
- Lines of code: 5

## Source Code

```cython
from quantlib.indexes.inflation_index cimport ZeroInflationIndex

cdef class UKRPI(ZeroInflationIndex):
    pass

```

## Detailed Analysis

### Classes Defined

- `UKRPI`

## Keywords Extracted

2 keywords identified (see `ukrpi.pxd_kw.md`)

## Related Files

**Imported modules:**

- `ZeroInflationIndex`
- `quantlib.indexes.inflation_index`

---
*Generated: 2025-11-18 08:04:21*
