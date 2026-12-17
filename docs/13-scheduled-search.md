# Add a scheduled search when your tools support it

The manual search loop can run on a schedule, but a prompt alone does not create a task. Use [the scheduled-search prompt](../prompts/19-scheduled-search.md) with an available scheduling tool. This repository installs no background service and contains no personal automation configuration.

## Define the task

Choose an exact time and timezone, for example 6:00 AM every day in [TIMEZONE]. Confirm whether weekends are included, the first intended run, the output destination and whether execution is device-only or hosted. Understand what must remain available: a local device/app, permitted browsing, current files and any chosen account connections. Do not assume an unattended run can complete a login or approval step.

The task should read the latest private career brief, evidence ledger, exclusions, tracker and prior search history. Reference current pointers rather than hard-coding a count or old resume. Keep personal paths, IDs, accounts, locations and actual schedule outside the public repository.

## Create and verify

1. Check existing tasks to avoid a duplicate. A recruiting-email tracker and a new-opportunity search may be different tasks; preserve unrelated work.
2. Resolve the requested time using the user's current timezone. Do not silently substitute UTC or a machine's different timezone.
3. Configure the supported scheduler with a clear search scope and output destination.
4. Read back active status and the saved schedule. Report a failure as a failure. If no scheduling tool is available, offer a manual calendar routine instead.
5. Review the first actual result and adjust the brief or search scope if needed. A saved schedule is not proof the first run succeeded.

## What each run should do

- Search for new or newly discovered suitable roles; broaden relevant titles and use funding/company-list leads where useful.
- **Verify the employer's exact posting and active application route**, plus location and mandatory requirements, before calling a role open and suitable. If blocked or unclear, label it unverified.
- Deduplicate against submitted applications, exclusions and previous reports. Do not repeat unchanged leads without a useful reason.
- Return a small shortlist with direct employer links, date checked, product/customer value, scope, pay evidence, posting-age evidence, fit and material gaps.
- Offer optional connection paths only when supported and wanted. Respect weak relationships, discomfort and do-not-contact choices.
- Record research separately from applications. Do not submit, send outreach or infer hiring-stage changes.
- Preserve a dated history and report source/access limitations. A no-results run can simply say no new strong matches were found.

File creation, private cloud backups or tracker edits require the candidate's chosen authorization and recipient rules. Never publish personal records to the public repository. Check the actual backup and save state before claiming success.

## Pause, resume and stop

Use the actual scheduling tool and verify the new state. Updating a prompt in chat does not necessarily change an already saved task. Recheck connections and execution settings after a device change, repair, sign-out or permission change. Do not promise uninterrupted monitoring or a completed run when access was unavailable.
