# AI OS Starter

Turn what you know into a system that can help run your business — without making an AI read your entire life story every time you ask it a question.

This starter combines two complementary ideas: Nate Herk’s AIS-OS gives us a practical way to build an AI-ready business. Jake Van Clief and McDermott’s Interpretable Context Methodology (ICM) shows how to organize the information so an agent can find and use just what it needs. This is an independent teaching adaptation by Enoch Leffingwell, not an official version of either project.

## The result

Your private working copy should eventually help you answer questions, act on verified information, complete repeatable work and improve while you focus on what only you can do.

1. **Context:** Teach the AI about your business, goals, offers, customers and preferences.
2. **Connections:** Give it appropriate, scoped access to the tools you already use.
3. **Capabilities:** Teach it repeatable tasks with instructions, inputs, outputs and an agreed check.
4. **Cadence:** Run a proven capability when a relevant event happens or on a useful schedule.

Start with one real business result. Do not automate an unproven process.

## Set it up

1. Create your own **private** repository before adding business context or connecting tools. **Do not click Fork:** a fork of this public repository is also public. If you see **Use this template**, choose **Create a new repository**, name it `[FirstName]-AI-OS` (for example, `Jordan-AI-OS`), select **Private**, then create it. Otherwise, choose **Code → Download ZIP**, extract it, and copy the files into a new private GitHub repository (include dotfiles such as `.gitignore`). Cloning a public repository onto your computer does not make the remote private. Open the new repository, verify its **Private** badge and make sure your AI is connected to that repository, not this starter. Follow the [mandatory privacy and onboarding check](setup/private-repo-check.md) before entering any real information. Never put real client data, credentials, or private recordings in this public starter. See [GitHub’s template guide](https://docs.github.com/en/repositories/creating-and-managing-repositories/creating-a-repository-from-a-template) and [fork visibility rules](https://docs.github.com/en/pull-requests/reference/forks).
2. Open that private copy with a file-capable AI assistant and paste the [first-time setup prompt](setup/onboarding-prompt.md). It will validate the destination before continuing with the [setup lesson](setup/CONTEXT.md).
3. Answer the [business interview](setup/interview.md) one question at a time. You can also give the private AI OS notes, transcripts, ideas or business documents without telling it where to file each item. The [intake rules](references/intake-routing.md) tell it how to route the information, update the right files, and create meaningful maps when needed. Try the [fictional intake practice](setup/intake-practice.md).
4. Register your existing apps and prove one read-only connection. Choose one manual task to eliminate, automate or delegate.
5. Build and test the smallest repeatable process using the [workflow template](_templates/workflow-CONTEXT.md). Only then consider scheduling it.
6. In your other projects, paste the [project handoff prompt](_templates/project-ai-os-bridge.md) to teach their agents to keep your AI OS up to date. The agent must have access to your verified private repo and your authorization for updates. Test with the [fictional project exercise](setup/project-handoff-practice.md) first.
7. Review the evidence with the [weekly review](setup/weekly-review.md), improve one meaningful limitation each week.

## Where things live

| File/folder | Purpose |
| --- | --- |
| [AGENTS.md](AGENTS.md) | Small entry map for agents |
| [CONTEXT.md](CONTEXT.md) | Workspace catalog |
| [context/](context/CONTEXT.md) | Owner, business, brand and source context |
| [references/](references/CONTEXT.md) | Stable instructions, policies, voice and reusable methods |
| [connections/](connections/CONTEXT.md) | Tool inventory and verified access |
| [workflows/](workflows/CONTEXT.md) | Repeatable work contracts and results |
| [projects/](projects/CONTEXT.md) | Active initiatives and decisions, linked to live tasks |
| [records/](records/CONTEXT.md) | Authorized records, with one home per fact |
| [_templates/](_templates/CONTEXT.md) | Blank, copyable patterns |
| [setup/](setup/CONTEXT.md) | Beginner onboarding, audits and weekly improvement |

A README is for a human browsing the repository. A CONTEXT file routes an AI or describes the exact job in a working folder. They should point to the same source facts, not keep two copies.

## A worked example

Follow the fictional [weekly content check](workflows/example-content-check/CONTEXT.md). The example requires no external tools and demonstrates selecting evidence, drafting and verifying the result. It stops before publication.

## Learn the foundations

- [Nate Herk — AIS-OS](https://github.com/nateherkai/AIS-OS): the Four Cs of an AI OS™ and Three Ms of AI™ (framework names attributed to Nate Herk).
- [Jake Van Clief — ICM Architect](https://github.com/RinDig/icm-architect) and [ICM paper](https://arxiv.org/abs/2603.16021): folder-based routing, contracts and selective context.
- [Attribution and scope](ATTRIBUTION.md).

No specific AI product, paid subscription, database, or scheduler is required to learn the method.
