# Documentation: test_swaption.py

## File Metadata

- **Path:** `test/test_swaption.py`
- **Size:** 2,433 bytes (52 lines)
- **Language:** python
- **Extension:** `.py`

## Overview

This is a python source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 3
- Lines of code: 52

## Source Code

```python
import unittest

from quantlib.indexes.swap.usd_libor_swap import UsdLiborSwapIsdaFixAm
from quantlib.instruments.make_swaption import MakeSwaption
from quantlib.pricingengines.api import BlackSwaptionEngine
from quantlib.instruments.swap import Swap
from quantlib.instruments.swaption import Settlement
from quantlib.pricingengines.api import BlackSwaptionEngine
from quantlib.termstructures.yields.api import FlatForward, HandleYieldTermStructure
from quantlib.time.api import (ModifiedFollowing, Period, Years,
                               Actual365Fixed, UnitedStates, Date)
from quantlib.settings import Settings

class TestQuantLibSwaption(unittest.TestCase):

    def setUp(self):
        Settings().evaluation_date = Date(27, 4, 2018)
        self.yc = HandleYieldTermStructure(FlatForward(forward=0.03, settlement_days=2,
                              daycounter=Actual365Fixed(),
                              calendar=UnitedStates()))
        self.index = UsdLiborSwapIsdaFixAm(Period(10, Years), self.yc)
        self.factory = (MakeSwaption(self.index, Period(2, Years), strike=0.0206).
                        with_underlying_type(Swap.Receiver).
                        with_settlement_type(Settlement.Cash).
                        with_settlement_method(Settlement.ParYieldCurve))

    def test_make_swaption(self):
        swaption = self.factory()
        self.assertEqual(swaption.settlement_type, Settlement.Cash)
        self.assertEqual(swaption.settlement_method, Settlement.ParYieldCurve)
        swap = swaption.underlying()
        self.assertEqual(swap.type, Swap.Receiver)
        self.assertEqual(swaption.type, Swap.Receiver)
        exercise_date = self.index.fixing_calendar.advance(
            Settings().evaluation_date,
            period=Period(2, Years),
            convention=ModifiedFollowing)
        self.assertEqual(swap.start_date, self.index.value_date(exercise_date))
        self.assertEqual(exercise_date, swaption.exercise.last_date)

    def test_pricing_engine(self):
        swaption = self.factory()
        pe = BlackSwaptionEngine(self.yc, 0.3)
        swaption.set_pricing_engine(pe)
        self.assertAlmostEqual(swaption.npv, 0.008420333)
        self.assertAlmostEqual(swaption.atm_forward, 0.030234093)
        self.assertAlmostEqual(swaption.vega, 0.0739748)
        self.assertAlmostEqual(swaption.annuity, 8.0781391)

if __name__ == '__main__':
    unittest.main()

```

## Detailed Analysis

### Classes Defined

- `TestQuantLibSwaption`

### Functions/Methods

- `setUp()`
- `test_make_swaption()`
- `test_pricing_engine()`

## Keywords Extracted

4 keywords identified (see `test_swaption.py_kw.md`)

## Related Files

**Imported modules:**

- `BlackSwaptionEngine`
- `FlatForward`
- `MakeSwaption`
- `Settings`
- `Settlement`
- `Swap`
- `UsdLiborSwapIsdaFixAm`
- `quantlib.indexes.swap.usd_libor_swap`
- `quantlib.instruments.make_swaption`
- `quantlib.instruments.swap`
- `quantlib.instruments.swaption`
- `quantlib.pricingengines.api`
- `quantlib.settings`
- `quantlib.termstructures.yields.api`
- `quantlib.time.api`

---
*Generated: 2025-11-18 08:04:21*
