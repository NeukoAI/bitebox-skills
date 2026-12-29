# Build a native story

Apply the save protocol in [the main skill](../SKILL.md) to every edit. Follow the current tool schemas, including conditional fields.

## Build from a brief

1. Translate the brief into the opening, visible actions, consequences, no-input behavior and endings. For each decision write down which state changes, where the viewer goes and how long they have. If unspecified, choose a low-risk reversible default and tell the creator. Check that source clips exist and timing fits before wiring them.
2. Inspect `schema_nodes`, `schema_node` and current flags for unfamiliar definitions. Read start, node IDs, titles, overlay owners, variables, wires and existing layout. Never infer endpoint IDs from labels or copy IDs across files.
3. For an opening, use `scene_add` with an unused `nodeId`, `title`, hosted `src` and `start: true` in a new empty story. For a sequential scene give `from: {nodeId}`. For alternative ending clips omit `from` and `start`. Use measured moving footage. A prompt-only scene is an unrendered draft.
4. For a two-way choice, create both destinations first. Example fields for `choice_add` after inserting the scenes, in addition to the strict write arguments:

```json
{
  "clipNodeId": "boarding",
  "overlayNodeId": "decision",
  "options": [
    { "label": "Rescue", "target": "rescue" },
    { "label": "Sail", "target": "sail" }
  ],
  "idleDefault": 0,
  "windowMs": 2000
}
```

The idle index is zero-based. This choice appears for the last two seconds and Rescue plays if the viewer waits. Inspect returned notes and read back actual timing. Missing duration can prevent the requested window from taking effect.

Prefer `choice_add` for a new overlay. When a supported import needs new options, use the local IDs Canvas assigns (`choice-0`, `choice-1` and so on, starting over on each overlay). Keep each output and default tied to the correct option. Identify a selection by the overlay ID and the option ID together. Preserve existing IDs when revising a file. Check that the labels are editable in Canvas. For a Set node supply a readable `props.statement` as well as the field name and typed value, so its card shows what changes. Inspect the card and play both outcomes.

## Change one copy

For an edit to one placed compound node, read `document_get` with `view: "full"`. Find the unique entry `pin` in the file’s `compounds` where `placement.definitionId === "compound:" + pin.id`. Request that pinned version with `compound_get({compoundId: pin.id, version: pin.version})`. Use the bare ID for this lookup. Keep the full `compound:` prefix for `expectedDefinitionId`. Stop if the pin or exact version is unavailable. Find the requested key in `payload.settings`. Check the field type, allowed values and where it appears. If the setting is hidden, missing or ambiguous, stop and explain what the creator can change in Canvas.

For a setting shown on the node or in the inspector, use `document_patch_node_content` on the **placed node**. Keep its `expectedDefinitionId`. Set `/props/compoundProps/<key>` using the setting key as one escaped JSON pointer segment. Preview the change, then apply it against the same revision. Verify the changed value and compare the other placements, version pin, wires and original. Play the affected path. Do not unpack, reset or save the original for this edit.

## Go beyond a fork

- Use `document_create_node` for enabled catalog definitions. Inspect `document_get` with `nodeId` for resolved endpoints. Use `node_configure` for supported dynamic ports, reread endpoints, then `document_connect` and `document_disconnect` on the exact wires. Check any removed endpoint's consumers first. Use `document_set_start` to change the opening. Use `document_arrange` on a new graph or requested rearrangement, preserving deliberate positions.
- Inspect the existing objects, rules and tags before `document_set_objects`, `document_set_rules` or `document_set_tags`. Preserve unrelated entries and frozen rules. For a timed hotspot, inspect the owning clip, region coordinates and active interval, then `document_set_hotspot_overlay_regions` with intact neighboring regions. Verify the active interval, missed taps, overlaps and route in the player.
- Make consequences visible in the graph. For a fuel decision, initialize fuel false. Taking fuel sets it true. Rescue and waiting set it false. Reconverge at one Dock clip. Signal reads fuel and sends the viewer to Escape if true or Stranded otherwise. Go dark and timeout both reach Hidden. Exercise the three first inputs against the three second inputs, including waits. Verify state on replay, restart and a second visit separately. Every authored loop needs a reachable exit.
- For reuse inspect `templates_list`, `templates_get`, `compound_get`, `compound_history` and `package_list`. Check dependencies, media access and shared instances. For `templates_insert`, require analytics read access and pin the reviewed numeric `version`. For `document_paste_nodes` between files, include the source file's `sourceRevisionId` as well as the destination's `expectedRevisionId`. Preview each operation and check its new IDs, wires and layout.
- Check the compound feature flag and analytics read permission first. Use `compound_unpack` only to expand the chosen instance. For an explicit `compound_reset`, show which local changes it discards and bind the reviewed `originalVersion`. `compound_prepare_run` saves instance data. It neither generates nor authorizes generation. Keep library publication, shared definition changes and code-authoring in Canvas. Never execute project code.

## Manage or exchange files

Match the requested operation to `project_rename`, `project_duplicate`, `project_fork`, `project_archive`, `project_unarchive` or `project_restore`. Check the source, destination and access first. A fork can have different visibility or attribution. Do not delete, change sharing or switch the active target implicitly. Read back the result.

For export, use the requested file and revision only. Supply the complete document through an authorized private delivery surface. Preserve unknown fields. If the content is truncated, contains secrets or the host lacks safe transfer, use Canvas export. For import, inspect format, definitions, media access and dependencies. Prefer a fresh file. Show the expected differences first. Only use `document_replace` for an explicit whole-file import if offered and authorized. Otherwise use Canvas import. Save a checkpoint before replacing content. Read back and compare nodes, wires, unknown keys, routes and actual playback. Never run imported scripts.

For a handoff, use an authenticated Canvas link returned for this project. Record file and revision. When the creator returns from Canvas, refresh the head and compare it to the handoff revision before resuming.
