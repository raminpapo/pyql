# Documentation: euribor.pxd

## File Metadata

- **Path:** `quantlib/indexes/ibor/euribor.pxd`
- **Size:** 134 bytes (9 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 2
- Functions/Methods: 2
- Lines of code: 9

## Source Code

```cython
from quantlib.indexes.ibor_index cimport IborIndex

cdef class Euribor(IborIndex):
    pass

cdef class Euribor6M(Euribor):
    pass


```

## Detailed Analysis

### Classes Defined

- `Euribor`
- `Euribor6M`

## Keywords Extracted

3 keywords identified (see `euribor.pxd_kw.md`)

## Related Files

**Imported modules:**

- `IborIndex`
- `quantlib.indexes.ibor_index`

---
*Generated: 2025-11-18 08:04:21*
