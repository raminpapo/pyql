# Documentation: _rngtraits.pxd

## File Metadata

- **Path:** `quantlib/math/randomnumbers/_rngtraits.pxd`
- **Size:** 1,464 bytes (33 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 3
- Functions/Methods: 11
- Lines of code: 33

## Source Code

```cython
from quantlib.types cimport BigNatural, Size
from ._inverse_cumulative_rsg cimport InverseCumulativeRsg
from ._sobol_rsg cimport SobolRsg
from ._randomsequencegenerator cimport RandomSequenceGenerator
from ._mt19937uniformrng cimport MersenneTwisterUniformRng
from ._zigguratgaussianrng cimport ZigguratGaussianRng
from ._xoshiro256starstaruniformrng cimport Xoshiro256StarStarUniformRng

cdef extern from 'ql/math/distributions/normaldistribution.hpp' namespace 'QuantLib' nogil:
    cdef cppclass InverseCumulativeNormal:
        pass

cdef extern from 'ql/math/randomnumbers/rngtraits.hpp' namespace 'QuantLib' nogil:
    cdef cppclass GenericPseudoRandom[URNG, IC]:
        ctypedef RandomSequenceGenerator[URNG] ursg_type
        ctypedef InverseCumulativeRsg[ursg_type, IC] rsg_type

        @staticmethod
        rsg_type make_sequence_generator(Size dimension,
                                         BigNatural seed)
    ctypedef GenericPseudoRandom[MersenneTwisterUniformRng, InverseCumulativeNormal] PseudoRandom

    cdef cppclass GenericLowDiscrepancy[URSG, IC]:
        ctypedef InverseCumulativeRsg[URSG, IC] rsg_type

        @staticmethod
        rsg_type make_sequence_generator(Size dimension,
                                         BigNatural seed)

    ctypedef GenericLowDiscrepancy[SobolRsg, InverseCumulativeNormal] LowDiscrepancy

ctypedef RandomSequenceGenerator[ZigguratGaussianRng[Xoshiro256StarStarUniformRng]] ZigguratPseudoRandom

```

## Detailed Analysis

### Classes Defined

- `InverseCumulativeNormal`

## Keywords Extracted

9 keywords identified (see `_rngtraits.pxd_kw.md`)

## Related Files

**Imported modules:**

- `._inverse_cumulative_rsg`
- `._mt19937uniformrng`
- `._randomsequencegenerator`
- `._sobol_rsg`
- `._xoshiro256starstaruniformrng`
- `._zigguratgaussianrng`
- `BigNatural`
- `InverseCumulativeRsg`
- `MersenneTwisterUniformRng`
- `RandomSequenceGenerator`
- `SobolRsg`
- `Xoshiro256StarStarUniformRng`
- `ZigguratGaussianRng`
- `quantlib.types`

---
*Generated: 2025-11-18 08:04:21*
