# Post-incident review template

> Reference procedure; not a record of a production drill.

## When to use

Service has recovered and follow-up work needs owners.

## Procedure

Write impact, detection time, mitigation time and a UTC timeline. Separate observed facts from hypotheses. Explain the triggering change and the conditions that allowed it to affect users. Include what made diagnosis easier and what delayed recovery.

## Evidence

Attach redacted logs, artifact revisions and test evidence. Give each corrective action an owner, acceptance criterion and due date. Prefer a regression test or observable safeguard over a reminder to be careful.

## Stop and recovery criteria

Do not close the review solely because traffic recovered. Track whether the promised safeguard was implemented and exercised; keep unresolved contributing factors visible.

## Reference

[Primary documentation](https://sre.google/workbook/postmortem-culture/)

[All procedures](README.md)
