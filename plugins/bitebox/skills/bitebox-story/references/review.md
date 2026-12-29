# Play, pinpoint and revise

## Open the saved version

Read the current file. Use `review_open({projectId,path,revisionId})` for the requested version. Check the returned version. Keep `viewId`, file and expiry together. Open the returned authenticated Bitebox `reviewUrl` as a visible top-level page in the host browser when available. Otherwise offer that private review link. Do not expose signed player or media URLs, use a local player or publish a draft to bypass sign-in. If login is required, let the creator sign in to the same account.

Play and Map should show the same revision. Explain where the viewer can act and what happens if they wait. To select a moment, have the creator pin it in the review, or use `review_pin` only for an explicit, unambiguous selection using the advertised inputs. Keep reviews in separate tabs distinct. Never infer a pin from whichever tab was last active.

## Resume a pin in another conversation

If the creator refers to a pin without identifying the review, ask them to use **Copy moment** and paste the reference. It carries the view ID, pin sequence and revision, without the project ID. Resolve the intended project separately. Use `review_get({projectId,viewId})` to verify the selected file and the current pin. Compare the copied view ID, pin sequence and revision with `viewId`, `pinSequence` and `revisionId`. If any differ, stop before editing. A later pin may refer to another choice. Ask for the intended pin again. If the review expired, reopen the requested version and have the creator pin it again.

## Resolve the edit

1. Read `review_get({projectId,viewId})` for the named review. Check `revisionId`, `pinSequence` and `moment`. A null moment means no pin. Check the scene, `visitOrdinal`, `timeMs`, route, owner overlay and option against the reviewed document. If “this” could mean two things, ask for a pin or precise scene. A typed edit naming one unique target can proceed without a pin.
2. Read the current head separately. Use `document_revision_get` with `view: "full"` for an earlier version and `document_diff` with explicit `fromRevisionId` and `toRevisionId` in this file. If the target, timing, state or route changed since review, show the conflict before applying anything. Unrelated saves must survive.
3. Identify shared dependencies. If two video nodes use the same source, change only the requested node's `/props/src` and verify the other remains unchanged. If the same node is visited twice, editing it affects both visits. To change only one visit, explain the need for a separate instance or condition. Reconfirm the view's pin sequence immediately before a pinned edit. Use the strict fields and preview procedure in [the main skill](../SKILL.md).

For “give this decision two more seconds,” determine the actual start and effective end from the overlay and measured clip, respecting trims. Hold the end fixed. Subtract 2000 ms from the current start. If there is insufficient room, explain the available duration and ask before changing the end or clip. For a 6-second clip starting the decision at 4 seconds, the new start is 2 seconds. With `document_patch_node_content`, the `patch` value for that example is:

```json
{
  "nodeId": "decision",
  "expectedDefinitionId": "choice-overlay",
  "edits": [
    { "operation": "set", "path": "/props/active/startMs", "value": 2000 }
  ]
}
```

Use the actual ID and definition. Keep end, labels, options, wires, state and idle destination intact. For a replacement, change only the requested use of the selected take or authorized hosted asset. Recheck dimensions, trim, duration and overlays.

## Prove and replay

- Read back the saved revision and diff. Confirm intended changes and untouched neighbors. Check `document_validate` with wire checks against the same head, then `playthrough_simulate({projectId,path,revisionId})`. Read `data.simulation` for endings, dead ends, loops, unreachable nodes, idle route, unknown durations and `choiceWindows`. Check displayed status, actual appearance and close times and reported problems. A truncated list cannot prove every input combination.
- Use `moves` only when supported. Test each decision, timeouts, state at convergence, revisits and restart. Separately play requested paths in the actual browser where available. List which routes were seen, simulated, skipped or blocked. No automated watch, paid review, live viewer action or metered runtime effect is authorized by an ordinary replay.
- For requested, authorized automated coverage, check for live side effects and cost first. Where allowed, use `watch_through_start` on the exact saved revision and `watch_through_get` with the returned `jobId`. Poll at the suggested interval. Each poll can advance the job. Report unsupported paths as untested and compare observed timing to simulation.
- For a valid prior selection use `review_replay({projectId,viewId,revisionId,pinSequence})` with the new saved revision and the prior sequence. Open the new authenticated review. Verify the intended visit and state. If expired, moved or unsafe to replay, disclose that and offer a fresh review from the start. Never silently select another route. Close only the requested view with `review_close({projectId,viewId})`. Closing does not undo saves.

## Undo and resume

Use `document_revisions` and diffs to identify the exact creator request and affected files. Invert only that change on the current head. Preserve later work. For example, undoing an ending replacement must keep an earlier timing edit. On overlap show the alternatives. For a requested full restore, compare intervening edits and confirm what would be lost, then use `document_restore` with the source revision and current expected head. This writes a new revision. Name milestones with `document_checkpoint_set` when useful. Recheck routes and replay after undo. On another device resume from saved history and open a fresh view.
