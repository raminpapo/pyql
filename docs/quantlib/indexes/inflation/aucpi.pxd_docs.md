# Documentation: aucpi.pxd

## File Metadata

- **Path:** `quantlib/indexes/inflation/aucpi.pxd`
- **Size:** 181 bytes (8 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 2
- Functions/Methods: 2
- Lines of code: 8

## Source Code

```cython
from quantlib.indexes.inflation_index cimport ZeroInflationIndex, YoYInflationIndex

cdef class AUCPI(ZeroInflationIndex):
    pass

cdef class YYAUCPI(YoYInflationIndex):
    pass

```

## Detailed Analysis

### Classes Defined

- `AUCPI`
- `YYAUCPI`

## Keywords Extracted

3 keywords identified (see `aucpi.pxd_kw.md`)

## Related Files

**Imported modules:**

- `ZeroInflationIndex`
- `quantlib.indexes.inflation_index`

---
*Generated: 2025-11-18 08:04:21*
