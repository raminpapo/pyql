# Documentation: calendar_registry.py

## File Metadata

- **Path:** `quantlib/time/calendar_registry.py`
- **Size:** 1,852 bytes (55 lines)
- **Language:** python
- **Extension:** `.py`

## Overview

This is a python source file.

**Code Statistics:**
- Classes: 0
- Functions/Methods: 2
- Lines of code: 55

## Source Code

```python
from quantlib.time.calendars.null_calendar import NullCalendar
from quantlib.time.calendars.weekends_only import WeekendsOnly
from quantlib.time.calendars.germany import Germany
from quantlib.time.calendars.united_states import UnitedStates
import quantlib.time.calendars.united_kingdom as uk
import quantlib.time.calendars.japan as jp
import quantlib.time.calendars.switzerland as sw
import quantlib.time.calendars.canada as ca
from quantlib.time.calendars.target import TARGET
from quantlib.util.object_registry import ObjectRegistry

#ISO-3166 country codes (http://en.wikipedia.org/wiki/ISO_3166-1)
ISO_3166_CALENDARS = {
    'TARGET': TARGET(),
    'NULL': NullCalendar(),
    'WO': WeekendsOnly(),
    'DEU': Germany(),
    'EUREX': Germany(Germany.Eurex),
    'FSE': Germany(Germany.FrankfurtStockExchange),
    'EUWAX': Germany(Germany.Euwax),
    'XETRA': Germany(Germany.Xetra),
    'GBR': uk.UnitedKingdom(),
    'LSE': uk.UnitedKingdom(uk.Market.Exchange),
    'LME': uk.UnitedKingdom(uk.Market.Metals),
    'USA': UnitedStates(),
    'USA-GVT-BONDS': UnitedStates(UnitedStates.GovernmentBond),
    'NYSE': UnitedStates(UnitedStates.NYSE),
    'NERC': UnitedStates(UnitedStates.NERC),
    'JPN': jp.Japan(),
    'CHE': sw.Switzerland(),
    'CAN': ca.Canada(),
}


def initialize_code_registry():
    registry = ObjectRegistry('Calendar')

    for code, calendar in ISO_3166_CALENDARS.items():
        registry.register(code, calendar)

    return registry

def initialize_name_registry():
    registry = ObjectRegistry('Calendar')

    for calendar in ISO_3166_CALENDARS.values():
        registry.register(calendar.name, calendar)

    return registry

code_registry = initialize_code_registry()
name_registry = initialize_name_registry()
calendar_from_name = code_registry.from_name
calendar_from_internal_name = name_registry.from_name

```

## Detailed Analysis


### Functions/Methods

- `initialize_code_registry()`
- `initialize_name_registry()`

## Keywords Extracted

22 keywords identified (see `calendar_registry.py_kw.md`)

## Related Files

**Imported modules:**

- `Germany`
- `NullCalendar`
- `ObjectRegistry`
- `TARGET`
- `UnitedStates`
- `WeekendsOnly`
- `quantlib.time.calendars.canada`
- `quantlib.time.calendars.germany`
- `quantlib.time.calendars.japan`
- `quantlib.time.calendars.null_calendar`
- `quantlib.time.calendars.switzerland`
- `quantlib.time.calendars.target`
- `quantlib.time.calendars.united_kingdom`
- `quantlib.time.calendars.united_states`
- `quantlib.time.calendars.weekends_only`

---
*Generated: 2025-11-18 08:04:21*
