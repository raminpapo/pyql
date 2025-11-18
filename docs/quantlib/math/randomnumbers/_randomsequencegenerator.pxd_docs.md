# Documentation: _randomsequencegenerator.pxd

## File Metadata

- **Path:** `quantlib/math/randomnumbers/_randomsequencegenerator.pxd`
- **Size:** 613 bytes (14 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 3
- Lines of code: 14

## Source Code

```cython
from libcpp.vector cimport vector
from quantlib.types cimport Real, Size
from quantlib._stochastic_process cimport StochasticProcess
from quantlib.methods.montecarlo._sample cimport Sample

cdef extern from 'ql/math/randomnumbers/randomsequencegenerator.hpp' namespace 'QuantLib' nogil:
    cdef cppclass RandomSequenceGenerator[RNG]:
        ctypedef Sample[vector[Real]] sample_type
        RandomSequenceGenerator(Size dimensionality,
                                const RNG& rgn)
        const sample_type& nextSequence() const
        const sample_type& lastSequence() const
        Size dimension() const

```

## Detailed Analysis

See source code above for implementation details.

## Keywords Extracted

5 keywords identified (see `_randomsequencegenerator.pxd_kw.md`)

## Related Files

**Imported modules:**

- `Real`
- `Sample`
- `StochasticProcess`
- `libcpp.vector`
- `quantlib._stochastic_process`
- `quantlib.methods.montecarlo._sample`
- `quantlib.types`
- `vector`

---
*Generated: 2025-11-18 08:04:21*
