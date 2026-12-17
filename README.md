# AI Job Search Playbook

A practical system for using AI to find suitable work, explain your experience, apply thoughtfully and stay organized.

Created by **Martin Thiele** to share a repeatable approach with colleagues navigating a job transition. Everything else in this repository is generic: blank templates, reusable prompts and illustrative placeholders. It contains no personal job-search records.

**Start here: [Quickstart](QUICKSTART.md).** For the complete paste-ready workflow, use [MASTER_PROMPT.md](MASTER_PROMPT.md). You do not need to code, install an agent or connect your accounts.

**If updating a resume feels overwhelming, start smaller:** [describe one real example and draft one bullet](docs/14-getting-started-without-a-perfect-resume.md). Rough notes are enough. Keep the original and decide what to change after you see the draft.

**Sharing with a colleague?** Use [the friendly note and find-it-yourself instructions](SHARING.md), including a Google query, an LLM search prompt and the address to type manually.

## What this system does

| Stage | Your input | AI-assisted work | Your decision |
|---|---|---|---|
| Define | Resume, preferences, accomplishment notes | Build a career brief and verified evidence ledger | Correct facts and set boundaries |
| Discover | A request, job link, company screenshot or funding lead | Search across employers and job boards; extract and verify leads | Pick a focused shortlist |
| Qualify | Career brief and current posting | Explain the real work, location, compensation, gaps and connections | Pursue, clarify, defer or skip |
| Prepare | Confirmed experience and target role | Tailor a resume, cover note and application answers | Approve every claim |
| Apply | Employer application page | Help fill it when available and authorized | Review, attest and submit |
| Track | Submission confirmation, messages and interview notes | Reconcile statuses, documents and next actions | Confirm missing or ambiguous evidence |
| Interview | Role description and your story bank | Create a short introduction, relevant stories and questions | Practice and supply honest details |

The repository supplies a workflow and prompts. It is not an automatic job scraper, application bot or background monitoring service. Account access and file creation depend on the tools available in your AI session. There is no guarantee of interviews or employment.

## Read the workflow

1. [Build your private workspace and career brief](docs/01-start-and-define.md).
2. [Search and verify roles](docs/02-search-and-verify.md).
3. [Use screenshots, company lists and funding news](docs/03-companies-and-funding.md).
4. [Research relationships and write outreach](docs/04-networking.md).
5. [Use job descriptions to uncover forgotten experience and improve your resume](docs/10-resume-discovery-loop.md), then [tailor and apply](docs/05-resumes-and-applications.md).
6. [Maintain the tracker and file archive](docs/06-tracking-and-files.md).
7. [Prepare for interviews and follow up](docs/07-interviews.md).
8. [Manage privacy, account connections and automation](docs/08-privacy-and-access.md).

## Start a session with this prompt

Copy the short [START_HERE_PROMPT.md](START_HERE_PROMPT.md), or the comprehensive [MASTER_PROMPT.md](MASTER_PROMPT.md), into ChatGPT, Codex or another AI tool. Then provide a redacted resume and complete the [career brief](templates/career-brief.md) in your own **private working folder**.

## Let job descriptions improve the master resume

A posting can trigger memories that a blank page does not. Ask the AI: "This role asks for [REQUIREMENT]. Have I done that, something comparable, or neither?" When an example comes to mind, clarify the situation, your actions, your team's actions and the result. Confirm the resulting claim before adding it to the evidence ledger.

That verified evidence can improve the master resume and a separate version tailored to the current role. Repeat across postings to build a stronger record and interview story bank. This is saved, iterative refinement of your documents; it is not a claim that the LLM permanently learns your history. A real skills gap remains a gap.

Use the focused [resume-discovery prompt](prompts/15-resume-discovery.md) with the [discovery log](templates/resume-discovery-log.md), or use the full master prompt for the whole search.

To begin a search:

> Use my career brief, verified experience ledger and tracker. Find suitable roles I have not applied to. Verify them on the employer's careers site. Show the actual work, direct application link, eligible work location, published pay, posting-age evidence, strongest fit and material gaps. Keep uncertain leads separate from verified openings. Do not apply or contact anyone.

## Ready-to-use materials

- [Prompt library](prompts/): intake, fresh searches, job reviews, screenshots, funding, networking, applications, inbox updates, interviews, weekly reviews and session handoffs.
- [Leadership questionnaire](templates/leadership-questionnaire.md) and [IC questionnaire](templates/ic-questionnaire.md): separate starting points for uncovering credible examples.
- [Recommendations as evidence leads](docs/11-questionnaires-and-recommendations.md): use sample feedback to trigger questions and confirm the underlying work.
- [LinkedIn update workflow](docs/12-linkedin-profile.md): preserve the existing profile, align it with confirmed experience, review changes and verify saves.
- [Friendly follow-up library](docs/15-follow-up-message-library.md): short editable messages for reconnecting, recruiter follow-ups, interview thanks and closing the loop.
- [Templates](templates/): career brief, evidence ledger, application tracker, networking tracker, stories, answers, interview sheet, weekly review and file index.
- [Illustrative walkthrough](examples/worked-example.md): a generic lead moving from discovery to a decision.
- [Source directory](docs/09-sources.md): employer verification, startup discovery and official account-access guidance.
- [Optional workspace setup](scripts/create_private_workspace.py): copies blank templates into a separate local directory; no network access.

## The rules that keep it useful

- **Verify on the employer's own careers site or its linked ATS before recommending a role or tailoring an application.** Open the exact role and application route; check location and mandatory requirements. An old search result, social post or aggregator listing is only a lead. If verification is blocked, label the role unverified.
- Verify a role's actual responsibilities. A manager title may have no direct reports; a customer role may be sales, support or production engineering.
- Confirm the employer can hire where you live. Remote does not mean worldwide, and some feeds group hybrid with remote.
- Choose your discovery sources: LinkedIn, Indeed, selected websites or a broad search. Employer-site verification still applies, and the report should state which sources were actually checked.
- Keep personal, team and company-wide results distinct. Never invent skills, degrees, dates, relationships or metrics.
- Record the exact employer, role and requisition. A rejection for one role does not close every role at the company.
- A tailored resume is not an application. A draft is not a sent message. Silence is not a rejection.
- Keep a copy of the actual answers you submit so you can discuss them in interviews.
- Keep a tracker from the start. Each application can improve the evidence ledger, master resume and later tailored versions; preserve the exact version already submitted.
- Treat network paths as optional. Platform connection degree is not relationship quality; choose only contacts you feel comfortable approaching.
- Put real resumes, emails, contacts and interview records outside this public repository.

## Optional daily search

Ask your AI tool to [configure a supported scheduled search](docs/13-scheduled-search.md), for example at 6:00 AM in your chosen timezone. Use the [scheduled-search prompt](prompts/19-scheduled-search.md), verify that the task is active and understand whether it runs on your device or in a hosted environment. This repository does not create an automation by itself or include anyone's personal schedule.

## Sharing and reuse

Share this repository's URL or download its ZIP using GitHub's **Code → Download ZIP**. A colleague can start with the Quickstart and blank templates. Forking is optional; keep completed templates and personal documents out of every public fork.

Reuse and adapt the material under the [MIT License](LICENSE). Submit generic improvements through [Contributing](CONTRIBUTING.md); do not post personal records in issues or pull requests.
