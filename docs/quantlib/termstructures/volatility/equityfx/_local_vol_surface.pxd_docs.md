# Documentation: _local_vol_surface.pxd

## File Metadata

- **Path:** `quantlib/termstructures/volatility/equityfx/_local_vol_surface.pxd`
- **Size:** 1,461 bytes (28 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 2
- Functions/Methods: 2
- Lines of code: 28

## Source Code

```cython
from libcpp cimport bool
from quantlib.types cimport Real, Time, Volatility
from quantlib.handle cimport Handle
from quantlib.termstructures._yield_term_structure cimport YieldTermStructure
from quantlib.time._date cimport Date
from quantlib._quote cimport Quote
from ._local_vol_term_structure cimport LocalVolTermStructure
from ._black_vol_term_structure cimport BlackVolTermStructure

cdef extern from 'ql/termstructures/volatility/equityfx/localvolsurface.hpp' namespace 'QuantLib' nogil:

    cdef cppclass LocalVolSurface(LocalVolTermStructure):
        # Local volatility surface derived from a Black vol surface
        # For details about this implementation refer to
        # "Stochastic Volatility and Local Volatility," in
        # "Case Studies and Financial Modelling Course Notes," by
        # Jim Gatheral, Fall Term, 2003
        # see www.math.nyu.edu/fellows_fin_math/gatheral/Lecture1_Fall02.pdf
        # bug this class is untested, probably unreliable.
        LocalVolSurface(const Handle[BlackVolTermStructure]& blackTS,
                        Handle[YieldTermStructure] riskFreeTS,
                        Handle[YieldTermStructure] dividendTS,
                        Handle[Quote] underlying)
        LocalVolSurface(const Handle[BlackVolTermStructure]& blackTS,
                        Handle[YieldTermStructure] riskFreeTS,
                        Handle[YieldTermStructure] dividendTS,
                        Real underlying)

```

## Detailed Analysis

### Classes Defined

- `LocalVolSurface`

## Keywords Extracted

4 keywords identified (see `_local_vol_surface.pxd_kw.md`)

## Related Files

**Imported modules:**

- `._black_vol_term_structure`
- `._local_vol_term_structure`
- `BlackVolTermStructure`
- `Date`
- `Handle`
- `LocalVolTermStructure`
- `Quote`
- `Real`
- `YieldTermStructure`
- `a`
- `bool`
- `libcpp`
- `quantlib._quote`
- `quantlib.handle`
- `quantlib.termstructures._yield_term_structure`

---
*Generated: 2025-11-18 08:04:21*
