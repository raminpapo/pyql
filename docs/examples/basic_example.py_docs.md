# Documentation: basic_example.py

## File Metadata

- **Path:** `examples/basic_example.py`
- **Size:** 2,358 bytes (87 lines)
- **Language:** python
- **Extension:** `.py`

## Overview

""" Simple example pricing a European option
using a Black&Scholes Merton process."""

**Code Statistics:**
- Classes: 0
- Functions/Methods: 0
- Lines of code: 87

## Source Code

```python
""" Simple example pricing a European option
using a Black&Scholes Merton process."""
from __future__ import print_function

from quantlib.instruments.api import (EuropeanExercise, PlainVanillaPayoff, OptionType,
                                      VanillaOption)
from quantlib.pricingengines.api import AnalyticEuropeanEngine
from quantlib.processes.black_scholes_process import BlackScholesMertonProcess
from quantlib.quotes import SimpleQuote
from quantlib.settings import Settings
from quantlib.time.api import TARGET, Actual365Fixed, today
from quantlib.termstructures.yields.api import FlatForward, HandleYieldTermStructure
from quantlib.termstructures.volatility.api import BlackConstantVol


settings = Settings.instance()
calendar = TARGET()

offset = 366

todays_date = today() - offset
settlement_date = todays_date + 2

settings.evaluation_date = todays_date

# options parameters
option_type = OptionType.Put
underlying = 36
strike = 40
dividend_yield = 0.00
risk_free_rate = 0.06
volatility = 0.20
maturity = settlement_date + 363
daycounter = Actual365Fixed()

underlyingH = SimpleQuote(underlying)

# bootstrap the yield/dividend/vol curves
flat_term_structure = HandleYieldTermStructure()
flat_dividend_ts = HandleYieldTermStructure()

flat_term_structure.link_to(
    FlatForward(
        reference_date=settlement_date,
        forward=risk_free_rate,
        daycounter=daycounter
    )
)

flat_dividend_ts.link_to(
    FlatForward(
        reference_date=settlement_date,
        forward=dividend_yield,
        daycounter=daycounter
    )
)

flat_vol_ts = BlackConstantVol(
    settlement_date, calendar, volatility, daycounter
)

black_scholes_merton_process = BlackScholesMertonProcess(
    underlyingH, flat_dividend_ts, flat_term_structure, flat_vol_ts
)

payoff = PlainVanillaPayoff(option_type, strike)

european_exercise = EuropeanExercise(maturity)

european_option = VanillaOption(payoff, european_exercise)


method = 'Black-Scholes'
analytic_european_engine = AnalyticEuropeanEngine(black_scholes_merton_process)

european_option.set_pricing_engine(analytic_european_engine)

print(
    'today: %s settlement: %s maturity: %s' % (
        todays_date, settlement_date, maturity
    )
)
print('NPV: %f\n' % european_option.net_present_value)


### EOF #######################################################################

```

## Detailed Analysis

See source code above for implementation details.

## Keywords Extracted

3 keywords identified (see `basic_example.py_kw.md`)

## Related Files

**Imported modules:**

- `AnalyticEuropeanEngine`
- `BlackConstantVol`
- `BlackScholesMertonProcess`
- `FlatForward`
- `Settings`
- `SimpleQuote`
- `TARGET`
- `__future__`
- `print_function`
- `quantlib.instruments.api`
- `quantlib.pricingengines.api`
- `quantlib.processes.black_scholes_process`
- `quantlib.quotes`
- `quantlib.settings`
- `quantlib.termstructures.volatility.api`

---
*Generated: 2025-11-18 08:04:21*
