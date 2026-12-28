# Schools Tracker

The master clock for this cycle. It reads the frontmatter of `fit-notes/` (see `AGENTS.md`), so edit a fit note, never this page. Requires the Obsidian **Dataview** plugin.

## All targets

Targets with no deadline yet have an empty Deadline cell: find the date.

```dataview
TABLE WITHOUT ID file.link AS Target, degree AS Degree, deadline AS Deadline, funding_deadline AS Funding, theme AS Theme, statement AS Statement, letters AS Letters, status AS Status
FROM "fit-notes"
WHERE school
SORT deadline ASC
```

## Next to submit

```dataview
TABLE WITHOUT ID file.link AS Target, deadline AS Deadline, status AS Status
FROM "fit-notes"
WHERE deadline AND (status = "researching" OR status = "drafting" OR status = "ready")
SORT deadline ASC
LIMIT 5
```

## Funding deadlines

```dataview
TABLE WITHOUT ID file.link AS Target, funding_deadline AS Funding, status AS Status
FROM "fit-notes"
WHERE funding_deadline AND status != "dropped" AND status != "rejected"
SORT funding_deadline ASC
```
