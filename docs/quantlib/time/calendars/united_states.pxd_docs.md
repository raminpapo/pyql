# Documentation: united_states.pxd

## File Metadata

- **Path:** `quantlib/time/calendars/united_states.pxd`
- **Size:** 720 bytes (31 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

        """ US calendars

        Attributes
        ----------
        Settlement
            generic settlement calendar
        NYSE
            New York stock exchange calendar
        GovernmentBond
            government-bond calendar
        NERC
            off-peak days for NERC
        LiborImpact
            Libor impact calendar
        FederalReserve
            Federal Reserve Bankwire System
        SOFR
            SOFR fixing calendar
        """

**Code Statistics:**
- Classes: 1
- Functions/Methods: 2
- Lines of code: 31

## Source Code

```cython
cdef extern from 'ql/time/calendars/unitedstates.hpp' namespace \
'QuantLib::UnitedStates' nogil:

    cpdef enum class Market:
        """ US calendars

        Attributes
        ----------
        Settlement
            generic settlement calendar
        NYSE
            New York stock exchange calendar
        GovernmentBond
            government-bond calendar
        NERC
            off-peak days for NERC
        LiborImpact
            Libor impact calendar
        FederalReserve
            Federal Reserve Bankwire System
        SOFR
            SOFR fixing calendar
        """
        Settlement
        NYSE
        GovernmentBond
        NERC
        LiborImpact
        FederalReserve
        SOFR

```

## Detailed Analysis

### Classes Defined

- `Market`

## Keywords Extracted

6 keywords identified (see `united_states.pxd_kw.md`)

## Related Files

*(No explicit imports/includes found)*

---
*Generated: 2025-11-18 08:04:21*
