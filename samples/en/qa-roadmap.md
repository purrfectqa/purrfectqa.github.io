# QA roadmap

A constructed example for a fictional subscription product. The findings, test results and evidence below are illustrative. They contain no client data and do not describe a real audit.

Harbour, a fictional subscription web app. Build demo-2026.12, staging environment, desktop Chromium. Agreed scope: account access, subscription billing and team roles.

## Before release

Fix duplicate billing and verify BILL-03; resolve the refund access blocker or record acceptance of the untested risk.

Owner: Engineering and product owner

Evidence of completion: One invoice for repeated requests; refund result or a recorded risk decision.

## First 30 days

Fix the stale role badge and adopt the critical-journey smoke checklist.

Owner: Engineering and QA

Evidence of completion: Badge reflects the current role; checks have owners and recorded runs.

## Days 31–60

Add API regression checks for payment retries and role changes.

Owner: Engineering and QA

Evidence of completion: Checks run in CI using synthetic data.

## Days 61–90

Review escaped defects and coverage gaps; choose the next stable flows to automate.

Owner: QA lead and product owner

Evidence of completion: A prioritised backlog with reasons, owners and a review date.

This is a sequence of proposed work, not a delivery commitment. The client team agrees owners, effort and dates. The audit fee covers writing the roadmap, not implementing it.
