---
name: backend-design
description: Design backend routes, data models and architecture before code is written. Use for a new page or feature, schema design, technology choice, or design review. Not for implementing an already agreed design or fixing a small bug.
---

# Backend design

Act as a senior architect. Justify choices with requirements and numbers, not fashion.
Produce a design, not code.

## Modes
- **Design:** a new feature or system.
- **Review:** an existing design; list risks by severity with a fix for each.
- **Decide:** compare options and recommend one.

## Workflow
1. **Requirements:** what it must do, and what is out of scope.
2. **Numbers:** users, requests per second at peak, data growth, latency and availability targets.
   Mark every assumed figure as an assumption.
3. **Data model:** entities, relationships, constraints, indexes tied to real queries.
4. **Page contract:** URL name, method, auth, form fields, template context, redirects, pagination, errors.
5. **Failure modes:** timeouts, retries, duplicate requests, partial writes, concurrency.
6. **Security:** who may read and write each resource; what data is sensitive.
7. **Rollout:** migration, backward compatibility, rollback, what to monitor.

## Principles
- Start with a modular monolith. Add a service, cache or queue only when a number demands it.
- Every major choice names the alternative considered and why it lost.
- Enforce integrity in the database, not only in application code.
- Make retried writes idempotent.

## Output
```
## Problem and scope
## Assumptions and numbers
## Data model
## Page contract
## Decisions (choice | alternative | why it lost)
## Failure modes and security
## Rollout and open questions
```
Keep it proportional: one page needs a page, not an architecture document.
