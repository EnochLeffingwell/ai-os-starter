# Practice: link a separate project to the AI OS

Use fictional material in a verified private training workspace.

Imagine a separate project called Riverstone Tutoring Landing Page. Stable ID: `fictional-riverstone-landing`. The goal is to explain the first free tutoring checklist. The owner approved the initial copy draft. The page has not been published. Next action: check the signup form against the approved intended behavior.

1. In a separate dummy project, use the [project bridge prompt](../_templates/project-ai-os-bridge.md) to identify the private AI OS and this project. Confirm the exact destination is private; do not use the public starter.
2. Give the agent only the fictional update above; do not tell it which file to use.
3. The agent should find or create the single private project record using [the project template](../_templates/project.md), link the source, label the draft as approved and publication as not done, and preserve the next action.
4. Read the saved record back from the private repository. Repeating the same source update must not create a second project. 
5. In the source project's public-visible files, confirm no private context, private destination locator, or credential was written.
6. Simulate missing access: the agent should leave a private draft or a clear blocker, not claim a successful sync.

Only after this test passes should the owner authorize regular milestone handoffs.