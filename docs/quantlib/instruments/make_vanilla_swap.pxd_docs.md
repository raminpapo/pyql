# Documentation: make_vanilla_swap.pxd

## File Metadata

- **Path:** `quantlib/instruments/make_vanilla_swap.pxd`
- **Size:** 177 bytes (7 lines)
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
include '../types.pxi'

cimport quantlib.instruments._make_vanilla_swap as _make_vanilla_swap

cdef class MakeVanillaSwap:
    cdef _make_vanilla_swap.MakeVanillaSwap* _thisptr

```

## Detailed Analysis

### Classes Defined

- `MakeVanillaSwap`

## Keywords Extracted

3 keywords identified (see `make_vanilla_swap.pxd_kw.md`)

## Related Files

**Imported modules:**

- `quantlib.instruments._make_vanilla_swap`

---
*Generated: 2025-11-18 08:04:21*
