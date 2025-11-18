# Documentation: api.py

## File Metadata

- **Path:** `quantlib/time/api.py`
- **Size:** 1,733 bytes (48 lines)
- **Language:** python
- **Extension:** `.py`

## Overview

"""
 Copyright (C) 2011, Enthought Inc
 Copyright (C) 2011, Patrick Henaff

 This program is distributed in the hope that it will be useful, but WITHOUT
 ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS
 FOR A PARTICULAR PURPOSE.  See the license for more details.
"""

**Code Statistics:**
- Classes: 0
- Functions/Methods: 0
- Lines of code: 48

## Source Code

```python
"""
 Copyright (C) 2011, Enthought Inc
 Copyright (C) 2011, Patrick Henaff

 This program is distributed in the hope that it will be useful, but WITHOUT
 ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS
 FOR A PARTICULAR PURPOSE.  See the license for more details.
"""

from .businessdayconvention import BusinessDayConvention
from .calendar import Calendar
from .businessdayconvention import (
    ModifiedFollowing, Following, ModifiedPreceding,
    Preceding, Unadjusted, HalfMonthModifiedFollowing, Nearest
    )
from .calendar_registry import calendar_from_name
from .calendars.jointcalendar import JointCalendar
from .calendars.null_calendar import NullCalendar
from .calendars.weekends_only import WeekendsOnly
from .calendars.united_kingdom import UnitedKingdom
from .calendars.united_states import UnitedStates
from .calendars.canada import Canada
from .calendars.poland import Poland
from .calendars.switzerland import Switzerland
from .calendars.japan import Japan
from .calendars.target import TARGET

from .daycounter import DayCounter
from .daycounters.simple import Actual360, Actual365Fixed
from .daycounters.thirty360 import Thirty360
from .daycounters.actual_actual import ActualActual


from .date import (
    Date, Months, Period, today, Years, Days, Weeks,
    January, February, March, April, May, June, July, August,
    September, November, December,
    Jan, Feb, Mar, Apr, Jun, Jul, Aug, Sep, Oct, Nov, Dec,
    pydate_from_qldate, qldate_from_pydate,
    local_date_time, universal_date_time

)
from .frequency import (
    Frequency, Daily, Monthly, Quarterly, Semiannual, Annual, NoFrequency, Once
)
from .schedule import Schedule
from .dategeneration import DateGeneration

```

## Detailed Analysis

See source code above for implementation details.

## Keywords Extracted

9 keywords identified (see `api.py_kw.md`)

## Related Files

**Imported modules:**

- `.businessdayconvention`
- `.calendar`
- `.calendar_registry`
- `.calendars.canada`
- `.calendars.japan`
- `.calendars.jointcalendar`
- `.calendars.null_calendar`
- `.calendars.poland`
- `.calendars.switzerland`
- `.calendars.target`
- `.calendars.united_kingdom`
- `.calendars.united_states`
- `.calendars.weekends_only`
- `.date`
- `.dategeneration`

---
*Generated: 2025-11-18 08:04:21*
