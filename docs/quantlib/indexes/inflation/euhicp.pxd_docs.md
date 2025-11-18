# Documentation: euhicp.pxd

## File Metadata

- **Path:** `quantlib/indexes/inflation/euhicp.pxd`
- **Size:** 286 bytes (14 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 4
- Functions/Methods: 4
- Lines of code: 14

## Source Code

```cython
from quantlib.indexes.inflation_index cimport ZeroInflationIndex, YoYInflationIndex

cdef class EUHICP(ZeroInflationIndex):
    pass

cdef class EUHICPXT(ZeroInflationIndex):
    pass

cdef class YYEUHICP(YoYInflationIndex):
    pass

cdef class YYEUHICPXT(YoYInflationIndex):
    pass

```

## Detailed Analysis

### Classes Defined

- `EUHICP`
- `EUHICPXT`
- `YYEUHICP`
- `YYEUHICPXT`

## Keywords Extracted

5 keywords identified (see `euhicp.pxd_kw.md`)

## Related Files

**Imported modules:**

- `ZeroInflationIndex`
- `quantlib.indexes.inflation_index`

---
*Generated: 2025-11-18 08:04:21*
