# Documentation: multipathgenerator.pxd

## File Metadata

- **Path:** `quantlib/methods/montecarlo/multipathgenerator.pxd`
- **Size:** 608 bytes (14 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 3
- Functions/Methods: 6
- Lines of code: 14

## Source Code

```cython
from . cimport _multipathgenerator as _mpg
from quantlib.math.randomnumbers._randomsequencegenerator cimport RandomSequenceGenerator
from quantlib.math.randomnumbers._rngtraits cimport PseudoRandom as QlPseudoRandom, LowDiscrepancy as QlLowDiscrepancy, ZigguratPseudoRandom


cdef class PseudoRandomMultiPathGenerator:
    cdef _mpg.MultiPathGenerator[QlPseudoRandom.rsg_type]* _thisptr

cdef class LowDiscrepancyMultiPathGenerator:
    cdef _mpg.MultiPathGenerator[QlLowDiscrepancy.rsg_type]* _thisptr

cdef class ZigguratMultiPathGenerator:
    cdef _mpg.MultiPathGenerator[ZigguratPseudoRandom]* _thisptr

```

## Detailed Analysis

### Classes Defined

- `PseudoRandomMultiPathGenerator`
- `LowDiscrepancyMultiPathGenerator`
- `ZigguratMultiPathGenerator`

## Keywords Extracted

5 keywords identified (see `multipathgenerator.pxd_kw.md`)

## Related Files

**Imported modules:**

- `.`
- `PseudoRandom`
- `RandomSequenceGenerator`
- `_multipathgenerator`
- `quantlib.math.randomnumbers._randomsequencegenerator`
- `quantlib.math.randomnumbers._rngtraits`

---
*Generated: 2025-11-18 08:04:21*
