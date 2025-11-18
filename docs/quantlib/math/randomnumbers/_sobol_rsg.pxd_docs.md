# Documentation: _sobol_rsg.pxd

## File Metadata

- **Path:** `quantlib/math/randomnumbers/_sobol_rsg.pxd`
- **Size:** 1,041 bytes (30 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 3
- Lines of code: 30

## Source Code

```cython
include '../../types.pxi'
from libcpp.vector cimport vector
from libc.stdint cimport uint_least32_t
from quantlib.methods.montecarlo._sample cimport Sample

cdef extern from 'ql/math/randomnumbers/sobolrsg.hpp' namespace 'QuantLib' nogil:
    cdef cppclass SobolRsg:
        ctypedef Sample[vector[Real]] sample_type
        enum DirectionIntegers:
            Unit
            Jaeckel
            SobolLevitan
            SobolLevitanLemieux
            JoeKuoD5
            JoeKuoD6
            JoeKuoD7
            Kuo
            Kuo2
            Kuo3
        # dimensionality must be <= PPMT_MAX_DIM
        SobolRsg(Size dimensionality,
                 unsigned long seed, # = 0,
                 DirectionIntegers directionIntegers) # = Jaeckel);
        # skip to the n-th sample in the low-discrepancy sequence
        void skipTo(uint_least32_t n)
        const vector[uint_least32_t]& nextInt32Sequence() const
        const SobolRsg.sample_type& nextSequence()
        const sample_type& lastSequence()
        Size dimension()

```

## Detailed Analysis

### Classes Defined

- `SobolRsg`

## Keywords Extracted

5 keywords identified (see `_sobol_rsg.pxd_kw.md`)

## Related Files

**Imported modules:**

- `Sample`
- `libc.stdint`
- `libcpp.vector`
- `quantlib.methods.montecarlo._sample`
- `uint_least32_t`
- `vector`

---
*Generated: 2025-11-18 08:04:21*
