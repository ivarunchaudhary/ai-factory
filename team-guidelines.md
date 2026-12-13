# Practice room protocol

Read your mandate first. Planner initializes control files before dispatch. Each action uses a new send with exactly one real recipient. Never type a second handle anywhere in the message. Refer to other roles by plain names. After sending, settle the incoming turn with jam_no_reply. Never send operator updates or acknowledgements.

1. Planner dispatches each foundation separately. Platform must not create a placeholder in a source file. Report pending integration if source is unavailable.
2. Builders submit READY only to Planner. Planner commits the combined snapshot. Checker verifies both foundations and reports only to Planner.
3. Planner requests the gate from Gatekeeper alone and ends the turn. Dispatch no feature stage until Gatekeeper returns CONTAINER PASS on that hash.
4. On the first Builder silence notice, resend the outstanding assignment once. On the second, reassign it to Builder-2 and record the change. A confirmed quota error triggers immediate takeover.
5. Checker sends a second confirmed feature failure to Debugger. Debugger sends a plan to the owner. A gate veto returns to the owner, then Planner, Checker and Planner before Gatekeeper can clear it.
6. Planner reconciles every stage with a verified tag or a skip reason. After RELEASE PASS commit FINAL HANDOVER in PROGRESS.md. End with jam_no_reply and no outbound post.
