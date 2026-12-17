# Keep a trustworthy tracker and archive

Choose one private tracker as the source of truth: Google Sheets, Excel, a local CSV or another access-restricted tool. The CSV templates can be imported manually; this repository does not automatically create a connected Sheet.

## Keep three types of records separate

| Record | Includes | Does not establish |
|---|---|---|
| Leads | Companies and unsubmitted roles worth researching | Application submitted |
| Applications | Exact employer, role, requisition, submission and hiring stage | Other roles at the same company are closed |
| Networking | Outreach, introductions, referrals and exploratory conversations | Interview or application unless separately confirmed |

Use [application-tracker.csv](../templates/application-tracker.csv), [networking-tracker.csv](../templates/networking-tracker.csv) and [artifact-index.csv](../templates/artifact-index.csv).

Use the career brief's application states: `lead`, `evaluating`, `preparing`, `ready_for_review`, `submitted`, `interviewing`, `offer`, `rejected`, `withdrawn`, `closed`, `on_hold`. Record interview scheduling/completion and reasons for skipping or closure as dated events. Preserve those events rather than replacing all history with the newest status.

An interview date passing does not prove completion. A positive candidate impression does not prove advancement. Record whether a change came from the candidate, an employer message or another source.

## Let each application improve the next one

Keep a tracker from the first application, even if it starts as a simple table. Link each role to the exact resume version, answers, evidence IDs and stories used. A posting, questionnaire or recommendation may reveal work missing from the master resume. Confirm that work, add it to the ledger, then improve the master and future tailored versions. Preserve any unanswered questions and genuine gaps.

Do not overwrite the historical copy of what was submitted. Better wording is not a new achievement, and a rejection alone does not reveal why the employer declined. Use the record to reduce repeated questions, strengthen future applications and prepare consistent interview answers.

## Private working folders

```text
my-private-job-search/
  profile/       # brief, evidence ledger, story bank
  leads/         # verified research and source links
  companies/     # each employer's role-specific artifacts
  applications/  # final answers, receipts, dates
  interviews/    # prep, feedback, next steps
  networking/    # private contacts and messages
  tracker/       # canonical tables and weekly reviews
  records/       # private HR or benefits material, if retained
```

Keep HR, separation, benefits, unemployment and other sensitive records isolated from professional collateral. Do not use the public repository for any of these folders.

## Backups and family sharing

If using a private cloud folder, inspect actual permissions. Share a professional summary or selected resume with a trusted person only when you want to. Keep completed application archives, raw messages, personal attestations and sensitive records in a separate owner-only location. Do not place private-file links in a shared tracker.

After creating or revising a file, record its version, source path, cloud destination, access class and backup status. Verify the uploaded file and sharing before marking it backed up. Preserve earlier files; a failed upload stays pending. A ZIP archive can preserve a complete kit, but inspect its contents before sharing.

## Weekly routine

Reconcile responses using [the update prompt](../prompts/08-reconcile-updates.md). Review active roles, upcoming calls, overdue next actions and uncertain statuses. Count submitted applications separately from networking and skipped leads. Do not treat silence as rejection or fabricate activity for any reporting requirement.
