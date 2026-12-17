# Start in about 30 minutes

You need an AI chat, a resume or rough work history, and a private folder. Connected accounts are optional.

If the resume is the hardest part, use [the first-step exercise](docs/14-getting-started-without-a-perfect-resume.md) or [its short prompt](prompts/20-resume-first-step.md). Start with one accomplishment, rough notes and one draft bullet; the complete setup can follow.

## 1. Create a private working folder

Keep this public playbook separate from your actual search. Copy the files in `templates/` into a folder outside the repository. A local folder, private cloud folder or access-restricted workspace can work. Review its actual sharing settings.

Optional, if you use Python:

```sh
python3 scripts/create_private_workspace.py --destination ../my-private-job-search
```

This creates directories and copies blank templates. It does not connect accounts, search for jobs or upload anything. It refuses to reuse an existing destination or create one inside the repository.

## 2. Establish the facts

Paste [the starter prompt](START_HERE_PROMPT.md) or the longer [master prompt](MASTER_PROMPT.md). Provide a redacted resume, complete `career-brief.md`, then use [the intake prompt](prompts/01-career-intake.md).

Set target work, location eligibility, remote/hybrid preferences, travel, salary preferences, leadership versus IC scope and honest technical comfort. Leave unknowns unknown.

Choose where to discover jobs too: LinkedIn, Indeed, specific websites or a broad search. Identify any sources that are required, preferred or excluded. These choices do not remove the need to verify shortlisted roles on the employer's site or linked ATS. The AI should report any chosen source it could not access.

Populate `verified-experience-ledger.csv` with claims you can support. Label your contribution, your team's contribution and company-level results separately. Capture incomplete education accurately.

Choose the [leadership questionnaire](templates/leadership-questionnaire.md) or [IC questionnaire](templates/ic-questionnaire.md) to build the first stories. Optional sanitized recommendation samples can help uncover strengths you have not described; use [the recommendation workflow](docs/11-questionnaires-and-recommendations.md) to verify what is behind the praise.

## 3. Choose an entry point

| What you have | Use this prompt |
|---|---|
| No specific role yet | [Fresh search](prompts/02-fresh-search.md) |
| A job link or copied description | [Review a job](prompts/03-review-job.md) |
| An image of companies from a social post | [Company screenshot](prompts/04-company-screenshot.md) |
| A funding announcement or investor portfolio | [Funding search](prompts/05-funding-search.md) |
| A company where someone may know you | [Network research](prompts/06-network-research.md) |

Request a small, reviewed shortlist. Ask for direct employer links and explicit reasons to pursue or skip. Recheck older recommendations before acting.

**Required gate:** open the employer's exact posting and its active application route, confirm work-location eligibility and mandatory requirements, and record the date checked. Search snippets, job alerts and social posts are leads. If the employer page cannot be verified, keep the lead marked unverified instead of presenting it as an open match.

## 4. Prepare one good application

First use [the resume discovery loop](docs/10-resume-discovery-loop.md) to uncover experience the posting reminds you of. Then use [Tailor the resume](prompts/07-tailor-and-apply.md) and [Application assistance](prompts/14-application-assistance.md). Review claims, required skills and the exact final resume. Confirm the correct file is attached. Save your final answers privately. You review legal acknowledgments, personal answers and submission yourself.

Record `prepared` until you submit. Change to `submitted` after your confirmation or an employer receipt. Keep the receipt privately.

## 5. Continue the loop

After a response, use [Reconcile updates](prompts/08-reconcile-updates.md). Before a call, use [Interview preparation](prompts/09-interview-prep.md). Review the pipeline with [Weekly review](prompts/11-weekly-review.md).

When a message would help, choose a template from [the follow-up library](docs/15-follow-up-message-library.md) and adapt it to the real event and relationship. Review the recipient, facts and attachment; a draft is not a sent message.

Use [the LinkedIn workflow](docs/12-linkedin-profile.md) to align the public profile with confirmed improvements. Preserve a before copy and review the exact changes before any live save. For network suggestions, decide which relationships are useful and comfortable; applying directly is always an option.

When switching chats or tools, share [a sanitized handoff](prompts/12-session-handoff.md) plus your current private brief and tracker. Do not assume a new session remembers attachments, has your account access or knows which versions are current.

Optional: use [the scheduled-search guide](docs/13-scheduled-search.md) and [prompt](prompts/19-scheduled-search.md) for a recurring scan. Confirm the time, timezone, active status, execution environment and output destination. A copied prompt alone does not schedule anything.
