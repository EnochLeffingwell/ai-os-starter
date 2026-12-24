# First step: verify the private AI OS

Never begin the business interview or save real content in the public starter.

## Create the correct repository

1. Open the starter on GitHub and choose **Use this template → Create a new repository**. Do not use Fork; forks of public repositories remain public.
2. Suggest a name based on the owner's first name: `[FirstName]-AI-OS`, for example `Jordan-AI-OS`. Let the owner confirm the name and account. If it already exists, inspect it; reuse it only if it is the intended private AI OS. Otherwise choose a different name.
3. Select **Private** at creation. If the template button is not available, create an independent private repository and copy the starter's ZIP files into it instead.
4. Open the new repository and verify its **Private** badge. Then connect or clone that repository, not the public starter.

## Required agent verification

Before the initial interview or a later write containing private context, determine the exact destination (owner and repository name). If working locally, confirm that the configured push remote points at that destination and the current working directory is the intended checkout. A clone is only a local copy; its source may still be public.

Use an authorized GitHub connection or GitHub's signed-in repository page to inspect the actual destination. Confirm the reported visibility is private. If the repository is not private, the selected remote is wrong, the account is unexpected, or privacy cannot be verified, stop and explain what has to be corrected. Do not casually change visibility or repurpose an existing public repository; previously exposed data may have been copied.

If no remote exists yet, use fictional examples only until the intended private destination is created and verified. Never store secrets (including keys, passwords and login codes), even in a private repository.

## Check

Return the verified repository's name, URL and visibility to the owner. Record the destination in the private workspace; do not publish it in another project's public instructions. Once the check passes, proceed with [onboarding](CONTEXT.md) and [intake](../references/intake-routing.md).

GitHub help: [create a repository from a template](https://docs.github.com/en/repositories/creating-and-managing-repositories/creating-a-repository-from-a-template), [fork visibility](https://docs.github.com/en/pull-requests/reference/forks).