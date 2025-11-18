# Documentation: make_ois.pxd

## File Metadata

- **Path:** `quantlib/instruments/make_ois.pxd`
- **Size:** 110 bytes (5 lines)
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
cimport quantlib.instruments._make_ois as _make_ois

cdef class MakeOIS:
    cdef _make_ois.MakeOIS* _thisptr

```

## Detailed Analysis

### Classes Defined

- `MakeOIS`

## Keywords Extracted

3 keywords identified (see `make_ois.pxd_kw.md`)

## Related Files

**Imported modules:**

- `quantlib.instruments._make_ois`

---
*Generated: 2025-11-18 08:04:21*
