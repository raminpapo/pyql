# Documentation: rngtraits.pxd

## File Metadata

- **Path:** `quantlib/math/randomnumbers/rngtraits.pxd`
- **Size:** 762 bytes (17 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 3
- Functions/Methods: 6
- Lines of code: 17

## Source Code

```cython
from ._inverse_cumulative_rsg cimport InverseCumulativeRsg
from ._randomsequencegenerator cimport RandomSequenceGenerator
from ._sobol_rsg cimport SobolRsg
from ._rngtraits cimport InverseCumulativeNormal
from ._mt19937uniformrng cimport MersenneTwisterUniformRng
from ._zigguratgaussianrng cimport ZigguratGaussianRng
from ._xoshiro256starstaruniformrng cimport Xoshiro256StarStarUniformRng

cdef class LowDiscrepancy:
    cdef InverseCumulativeRsg[SobolRsg, InverseCumulativeNormal]* _thisptr

cdef class PseudoRandom:
    cdef InverseCumulativeRsg[RandomSequenceGenerator[MersenneTwisterUniformRng], InverseCumulativeNormal]* _thisptr

cdef class FastPseudoRandom:
    cdef RandomSequenceGenerator[ZigguratGaussianRng[Xoshiro256StarStarUniformRng]]* _thisptr

```

## Detailed Analysis

### Classes Defined

- `LowDiscrepancy`
- `PseudoRandom`
- `FastPseudoRandom`

## Keywords Extracted

6 keywords identified (see `rngtraits.pxd_kw.md`)

## Related Files

**Imported modules:**

- `._inverse_cumulative_rsg`
- `._mt19937uniformrng`
- `._randomsequencegenerator`
- `._rngtraits`
- `._sobol_rsg`
- `._xoshiro256starstaruniformrng`
- `._zigguratgaussianrng`
- `InverseCumulativeNormal`
- `InverseCumulativeRsg`
- `MersenneTwisterUniformRng`
- `RandomSequenceGenerator`
- `SobolRsg`
- `Xoshiro256StarStarUniformRng`
- `ZigguratGaussianRng`

---
*Generated: 2025-11-18 08:04:21*
