# Documentation: index_manager.pyx

## File Metadata

- **Path:** `quantlib/indexes/index_manager.pyx`
- **Size:** 225 bytes (9 lines)
- **Language:** cython
- **Extension:** `.pyx`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 2
- Lines of code: 9

## Source Code

```cython
# cython: c_string_type=unicode, c_string_encoding=ascii
cimport quantlib.indexes._index_manager as _im

cdef class IndexManager:

    @staticmethod
    def histories():
        return _im.IndexManager.instance().histories()

```

## Detailed Analysis

### Classes Defined

- `IndexManager`

### Functions/Methods

- `histories()`

## Keywords Extracted

3 keywords identified (see `index_manager.pyx_kw.md`)

## Related Files

**Imported modules:**

- `quantlib.indexes._index_manager`

---
*Generated: 2025-11-18 08:04:21*
