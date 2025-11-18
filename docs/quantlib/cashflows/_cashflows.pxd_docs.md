# Documentation: _cashflows.pxd

## File Metadata

- **Path:** `quantlib/cashflows/_cashflows.pxd`
- **Size:** 4,418 bytes (108 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 2
- Lines of code: 108

## Source Code

```cython
from libcpp cimport bool
from libcpp.pair cimport pair
from quantlib.time._date cimport Date
from quantlib.types cimport Rate, Real
from quantlib.termstructures._yield_term_structure cimport YieldTermStructure
from .._cashflow cimport Leg

cdef extern from 'ql/cashflows/cashflows.hpp' namespace 'QuantLib':
    cdef cppclass CashFlows:
        @staticmethod
        Date startDate(const Leg& leg)

        @staticmethod
        Date maturityDate(const Leg& leg)

        @staticmethod
        bool isExpired(const Leg& leg,
                       bool includeSettlementDateFlows,
                       Date settlementDate = Date())

        @staticmethod
        Date previousCashFlowDate(const Leg& leg,
                                  bool includeSettlementDateFlows,
                                  Date settlementDate)# = Date())

        @staticmethod
        Date nextCashFlowDate(const Leg& leg,
                              bool includeSettlementDateFlows,
                              Date settlementDate)# = Date())

        @staticmethod
        Real previousCashFlowAmount(const Leg& leg,
                                   bool includeSettlementDateFlows,
                                   Date settlementDate)# = Date())
        @staticmethod
        Real nextCashFlowAmount(const Leg& leg,
                                bool includeSettlementDateFlows,
                                Date settlementDate)# = Date())
        # static Rate
        # previousCouponRate(const Leg& leg,
        #                    bool includeSettlementDateFlows,
        #                    Date settlementDate = Date());
        # static Rate
        # nextCouponRate(const Leg& leg,
        #                bool includeSettlementDateFlows,
        #                Date settlementDate = Date());

        # static Real
        # nominal(const Leg& leg,
        #         bool includeSettlementDateFlows,
        #         Date settlDate = Date());
        # static Date
        # accrualStartDate(const Leg& leg,
        #                  bool includeSettlementDateFlows,
        #                  Date settlDate = Date());
        # static Date
        # accrualEndDate(const Leg& leg,
        #                bool includeSettlementDateFlows,
        #                Date settlementDate = Date());
        # static Date
        # referencePeriodStart(const Leg& leg,
        #                      bool includeSettlementDateFlows,
        #                      Date settlDate = Date());
        # static Date
        # referencePeriodEnd(const Leg& leg,
        #                    bool includeSettlementDateFlows,
        #                    Date settlDate = Date());
        # static Time
        # accrualPeriod(const Leg& leg,
        #               bool includeSettlementDateFlows,
        #               Date settlementDate = Date());
        # static Date::serial_type
        # accrualDays(const Leg& leg,
        #             bool includeSettlementDateFlows,
        #             Date settlementDate = Date());
        # static Time
        # accruedPeriod(const Leg& leg,
        #               bool includeSettlementDateFlows,
        #               Date settlementDate = Date());
        # static Date::serial_type
        # accruedDays(const Leg& leg,
        #             bool includeSettlementDateFlows,
        #             Date settlementDate = Date());
        # static Real
        # accruedAmount(const Leg& leg,
        #               bool includeSettlementDateFlows,
        #               Date settlementDate = Date());
        @staticmethod
        Real npv(const Leg& leg,
                 const YieldTermStructure& discountCurve,
                 bool includeSettlementDateFlows,
                 Date settlementDate, # = Date(),
                 Date npvDate) # = Date())

        @staticmethod
        Real bps(const Leg& leg,
                 const YieldTermStructure& discountCurve,
                 bool includeSettlementDateFlows,
                 Date settlementDate, # = Date(),
                 Date npvDate) # = Date())

        @staticmethod
        pair[Real, Real] npvbps(const Leg& leg,
                                const YieldTermStructure& discountCurve,
                                bool includeSettlementDateFlows,
                                Date settlementDate, # = Date(),
                                Date npvDate) #= Date())

```

## Detailed Analysis

### Classes Defined

- `CashFlows`

## Keywords Extracted

3 keywords identified (see `_cashflows.pxd_kw.md`)

## Related Files

**Imported modules:**

- `.._cashflow`
- `Date`
- `Leg`
- `Rate`
- `YieldTermStructure`
- `bool`
- `libcpp`
- `libcpp.pair`
- `pair`
- `quantlib.termstructures._yield_term_structure`
- `quantlib.time._date`
- `quantlib.types`

---
*Generated: 2025-11-18 08:04:21*
