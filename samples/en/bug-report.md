# A retried payment creates a second invoice

A constructed example for a fictional subscription product. The findings, test results and evidence below are illustrative. They contain no client data and do not describe a real audit.

BUG-001. Severity: high. Suggested priority: P1, to be agreed with the product owner. Linked check: BILL-03.

## Preconditions

A sandbox account on the monthly plan, an approved test card and a proxy that can delay the first payment response. Use the same request key for the retry.

## Steps to reproduce

1. Submit one subscription payment with request key demo-pay-104.
2. Delay the response so the client offers a retry.
3. Retry with the same request key, then let both responses complete.
4. Review the invoice list and the synthetic sandbox event record.

## Expected

One payment and one invoice. The retry returns the outcome of the original request.

## Observed in this example

Two invoices, INV-DEMO-104-A and INV-DEMO-104-B, each for EUR 29, are created for the same request key. This could lead to duplicate billing.

## Evidence

Illustrative event record: request demo-pay-104 → invoice INV-DEMO-104-A; retry demo-pay-104 → invoice INV-DEMO-104-B. These identifiers are invented for this example.
