# Documentation: _gsr.pxd

## File Metadata

- **Path:** `quantlib/models/shortrate/onefactormodels/_gsr.pxd`
- **Size:** 1,596 bytes (39 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 2
- Lines of code: 39

## Source Code

```cython
from libcpp.vector cimport vector
from quantlib.types cimport Real
from quantlib.time._date cimport Date
from quantlib.handle cimport Handle
from ._gaussian1dmodel cimport Gaussian1dModel
from ..._model cimport CalibratedModel


cdef extern from 'ql/models/shortrate/onefactormodels/gsr.hpp' namespace 'QuantLib' nogil:
    cdef cppclass Gsr(Gaussian1dModel, CalibratedModel):
          # constant mean reversion
          Gsr(const Handle[YieldTermStructure]& termStructure,
              vector[Date] volstepdates,
              const vector[Real]& volatilities,
              Real reversion,
              Real T #= 60.0);
              )
          # piecewise mean reversion (with same step dates as volatilities)
          Gsr(const Handle[YieldTermStructure]& termStructure,
              vector[Date] volstepdates,
              const vector[Real]& volatilities,
              const vector[Real]& reversions,
              Real T #= 60.0)
              )
          # constant mean reversion with floating model data
          Gsr(const Handle[YieldTermStructure]& termStructure,
              vector[Date] volstepdates,
              vector[Handle[Quote]] volatilities,
              const Handle[Quote]& reversion,
              Real T #= 60.0);
              )
          # piecewise mean reversion with floating model data
          Gsr(const Handle[YieldTermStructure]& termStructure,
              std::vector[Date] volstepdates,
              std::vector[Handle[Quote]] volatilities,
              std::vector[Handle[Quote]] reversions,
              Real T #= 60.0);
              )

```

## Detailed Analysis

### Classes Defined

- `Gsr`

## Keywords Extracted

3 keywords identified (see `_gsr.pxd_kw.md`)

## Related Files

**Imported modules:**

- `..._model`
- `._gaussian1dmodel`
- `CalibratedModel`
- `Date`
- `Gaussian1dModel`
- `Handle`
- `Real`
- `libcpp.vector`
- `quantlib.handle`
- `quantlib.time._date`
- `quantlib.types`
- `vector`

---
*Generated: 2025-11-18 08:04:21*
