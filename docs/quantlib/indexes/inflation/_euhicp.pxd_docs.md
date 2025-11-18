# Documentation: _euhicp.pxd

## File Metadata

- **Path:** `quantlib/indexes/inflation/_euhicp.pxd`
- **Size:** 771 bytes (18 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 4
- Functions/Methods: 5
- Lines of code: 18

## Source Code

```cython
from libcpp cimport bool
from .._inflation_index cimport ZeroInflationIndex, YoYInflationIndex
from quantlib.handle cimport Handle
from quantlib.termstructures._inflation_term_structure cimport ZeroInflationTermStructure, YoYInflationTermStructure

cdef extern from 'ql/indexes/inflation/euhicp.hpp' namespace 'QuantLib' nogil:
    cdef cppclass EUHICP(ZeroInflationIndex):
        EUHICP(const Handle[ZeroInflationTermStructure]& ts)

    cdef cppclass EUHICPXT(ZeroInflationIndex):
        EUHICPXT(const Handle[ZeroInflationTermStructure]& ts)

    cdef cppclass YYEUHICP(YoYInflationIndex):
        YYEUHICP(const Handle[YoYInflationTermStructure]& ts)

    cdef cppclass YYEUHICPXT(YoYInflationIndex):
        YYEUHICPXT(const Handle[YoYInflationTermStructure]& ts)

```

## Detailed Analysis

### Classes Defined

- `EUHICP`
- `EUHICPXT`
- `YYEUHICP`
- `YYEUHICPXT`

## Keywords Extracted

6 keywords identified (see `_euhicp.pxd_kw.md`)

## Related Files

**Imported modules:**

- `.._inflation_index`
- `Handle`
- `ZeroInflationIndex`
- `ZeroInflationTermStructure`
- `bool`
- `libcpp`
- `quantlib.handle`
- `quantlib.termstructures._inflation_term_structure`

---
*Generated: 2025-11-18 08:04:21*
