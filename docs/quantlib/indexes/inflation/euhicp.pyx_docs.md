# Documentation: euhicp.pyx

## File Metadata

- **Path:** `quantlib/indexes/inflation/euhicp.pyx`
- **Size:** 918 bytes (22 lines)
- **Language:** cython
- **Extension:** `.pyx`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 4
- Functions/Methods: 8
- Lines of code: 22

## Source Code

```cython
from . cimport _euhicp
from libcpp cimport bool
from quantlib.termstructures.inflation_term_structure cimport (
    ZeroInflationTermStructure, YoYInflationTermStructure)

cdef class EUHICP(ZeroInflationIndex):
    def __init__(self, ZeroInflationTermStructure ts=ZeroInflationTermStructure()):
        self._thisptr.reset(new _euhicp.EUHICP(ts._handle))


cdef class EUHICPXT(ZeroInflationIndex):
    def __init__(self, ZeroInflationTermStructure ts=ZeroInflationTermStructure()):
        self._thisptr.reset(new _euhicp.EUHICPXT(ts._handle))

cdef class YYEUHICP(YoYInflationIndex):
    def __init__(self, YoYInflationTermStructure ts=YoYInflationTermStructure()):
        self._thisptr.reset(new _euhicp.YYEUHICP(ts._handle))

cdef class YYEUHICPXT(YoYInflationIndex):
    def __init__(self, YoYInflationTermStructure ts=YoYInflationTermStructure()):
        self._thisptr.reset(new _euhicp.YYEUHICPXT(ts._handle))

```

## Detailed Analysis

### Classes Defined

- `EUHICP`
- `EUHICPXT`
- `YYEUHICP`
- `YYEUHICPXT`

### Functions/Methods

- `__init__()`
- `__init__()`
- `__init__()`
- `__init__()`

## Keywords Extracted

6 keywords identified (see `euhicp.pyx_kw.md`)

## Related Files

**Imported modules:**

- `.`
- `_euhicp`
- `bool`
- `libcpp`
- `quantlib.termstructures.inflation_term_structure`

---
*Generated: 2025-11-18 08:04:21*
