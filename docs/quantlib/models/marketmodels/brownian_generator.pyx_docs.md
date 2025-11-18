# Documentation: brownian_generator.pyx

## File Metadata

- **Path:** `quantlib/models/marketmodels/brownian_generator.pyx`
- **Size:** 739 bytes (25 lines)
- **Language:** cython
- **Extension:** `.pyx`

## Overview

""" len(v) needs to be equal to number of factors

**Code Statistics:**
- Classes: 2
- Functions/Methods: 8
- Lines of code: 25

## Source Code

```cython
from libcpp.vector cimport vector
from quantlib.types cimport Real, Size

cdef class BrownianGenerator:
    def next_step(self, vector[Real] v):
        """ len(v) needs to be equal to number of factors """
        return self.gen.get().nextStep(v)

    def next_path(self):
        return self.gen.get().nextPath()

    @property
    def number_of_factors(self):
        return self.gen.get().numberOfFactors()

    @property
    def number_of_steps(self):
        return self.gen.get().numberOfSteps()

cdef class BrownianGeneratorFactory:
    def create(self, Size factors, Size steps):
        cdef BrownianGenerator r = BrownianGenerator.__new__(BrownianGenerator)
        r.gen = self.factory.create(factors, steps)
        return r

```

## Detailed Analysis

### Classes Defined

- `BrownianGenerator`
- `BrownianGeneratorFactory`

### Functions/Methods

- `next_step()`
- `next_path()`
- `number_of_factors()`
- `number_of_steps()`
- `create()`

## Keywords Extracted

8 keywords identified (see `brownian_generator.pyx_kw.md`)

## Related Files

**Imported modules:**

- `Real`
- `libcpp.vector`
- `quantlib.types`
- `vector`

---
*Generated: 2025-11-18 08:04:21*
