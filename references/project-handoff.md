# Project handoff — keep the private AI OS current

One job: consolidate durable information from an authorized project into the owner's verified private AI OS, without duplicating the active work tracker.

## Inputs

- Working: exact source project, stable project ID or repository, latest meaningful change, supporting link or evidence, accountable owner if known.
- Reference: [privacy check](../setup/private-repo-check.md), [intake rules](intake-routing.md), [source authority](source-authority.md), and the matching [project record](../projects/CONTEXT.md).
- Do not load unrelated client records, raw secrets, unapproved transcripts or the whole source workspace.

## Process

1. Confirm the owner has authorized a handoff for this project and both source and private destination are accessible. Verify the actual private AI OS destination every time sensitive or nonpublic context would be written. Never use the public starter or the source project's remote as a substitute. Apply the separate project's instructions and existing approval requirements.
2. Locate one canonical project record by stable ID, link or verified identity; do not create another when one exists. If a new record is needed, follow the intake guide and use the [project template](../_templates/project.md) and nearest CONTEXT map.
3. After a meaningful decision, shipped change, resolved blocker, verified milestone, or material status change, update this record with the goal, dated decision or outcome, verified status, blocker, next action and exact evidence link. Preserve source project authority. Label proposals and unverified results. Do not sync every chat message or every code edit.
4. Link to original artifacts and live tasks; keep full code, media and logs with the source project. Do not transfer secrets, personal/client content unless specifically authorized and appropriate, or access details to a public repo.
5. Save only within the authorized scope, using the exact verified destination. Avoid overwriting someone else's edit or creating duplicate updates; compare current record and stable source evidence before writing. If the owner approves automatic synchronization, use the normal authorized connection and verified branch. No force-push or bypass. If access or approval is missing, prepare a private draft and say what is needed. A GitHub commit, queued job, or attempted API call alone is not proof of the update.

## Outputs

- One current private AI OS project record with source link and date.
- Optional relevant durable context, if separately routed by the intake guide. Project source code and current live task state stay where they belong.
- A concise receipt only on meaningful updates or blockers.

## Check

Read back the exact destination and record, compare to the source evidence, and confirm that the update appears once, with no sensitive content in a public source project. Do not claim success if the write was merely proposed or pending.

## What automatic means

The [project bridge prompt](../_templates/project-ai-os-bridge.md) is for agents that load project instructions and can reach the private AI OS. A project session can make an authorized handoff at its checkpoints. Unattended updates require a separately tested trigger or schedule and appropriate access; do not imply this template installs one.

Use the [fictional handoff exercise](../setup/project-handoff-practice.md) before authorizing real project updates.
