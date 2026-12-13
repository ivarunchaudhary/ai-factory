# AI Factory submission worksheet

The [event rules](https://starfieldlabs.ai/ai-hackathons/dark-factory-hackathon) require a run starting at kickoff. Use this worksheet to prepare the entry and update it with the official results.

## Title

AI Factory — six coding agents and an offline release gate

## Short description

A BAND room turns one job into a tested service. Two builders work on separate files. Checker retests a clean commit, and Gatekeeper can block a release even when the host tests pass.

## Project description

A working directory can hide a broken release. During practice, our team saw a container pass locally even though the tagged commit lacked a source file. We changed how agents hand off work. The builders now report the exact paths they touched, and Planner commits the two foundations together. Checker tests an archive of that commit in a clean directory. Gatekeeper builds an offline image from the same revision and checks its behavior before releasing it.

The BAND room records who received each finding, how the owner responded and who verified the fix. A separate Debugger proposes a new approach after repeated failures. The run log records unresolved stages so judges can see what worked and what remains incomplete.

## Repository

[github.com/ivarunchaudhary/ai-factory](https://github.com/ivarunchaudhary/ai-factory)

## Submission checklist

- [ ] Confirm the team name and membership on Starfield.
- [ ] Publish the official solution, its build instructions and reviewed producing-room export in the same public repository.
- [ ] Verify the delivered commit from a fresh anonymous clone with outbound networking disabled during build and runtime.
- [ ] Record the producing BAND Desktop room and the application walkthrough together in a video of five minutes or less.
- [ ] Prepare the final PDF using official measurements and identify reused code.
- [ ] Submit before December 21, 2026 at 17:00 UTC.

## Evidence to include

- Describe the official task, stage count, exact service behavior and measured elapsed time.
- Name the release commit, independent tests and any skipped stages. Disclose every operator intervention.
- Show one finding with its owner, specific repair and independent sign-off. Identify actual model versions, dependencies and any approved automation.
- Confirm the public repository URL from an anonymous clone. Verify member registration, license review and organizer instructions. Attach the required live footage, room export and final PDF.
