# Generation checks and repairs

Use Python 3.9+ from the skill directory. Keep one local JSON file per clip and branch. This is a production note. Send only the prompt and the actual assets to the model.

## Choosing references

Read the approved script in viewing order, once per path. Give recurring objects distinct IDs. Make one row per shot with the script beat, incoming state, visible action, outgoing state, forbidden reveals and required assets. Both endings inherit the same choice frame. A change to a beat invalidates its rows and dependent shots until checked again.

| The Refund Counter | Action and exit | Images to use |
|---|---|---|
| Counter | Nell points to Dad. The only visible cape stays clasped to Dad. | Nell in overalls, caped Dad, clerk, clear counter. No cape rack or separate cape sheet. |
| Retirement | Dad unclasps that cape once and folds it over his arm. | Start with caped Dad. Check the handoff to his arm before continuing. |
| Choice | Dad holds the long cape. The clerk reveals the short one on a peg. | Dad with bare shoulders and folded cape, Nell in overalls, cabinet with one short cape. |
| Flight | Dad puts his back on. The clerk fastens the small one on Nell. | Start from the choice. Use both flying outfits only after fastening. After Dad returns his, switch to his plain suit. |
| Bike | Dad gives the folded cape to the clerk. Only she flies. | Start from the choice. Then use plain Dad, Nell in overalls and bike alone. Keep the clerk out of the bakery close-up. |

Check every view on each sheet, including reflections, background racks and incidental props. Separate permanent identity from removable wardrobe. A bike sheet with three cape drawings fails even if the bike is perfect. Replace a conflicting sheet before changing the prompt. For a transfer, use the starting state and describe the action. Split the shot if competing before and after images would show two copies. Review the actual first, transfer and last frames and both sides of the cut before accepting it.

## Before spending credits

Start with the approved script and the preceding take. For each critical object track quantity, owner, hand or support, location, condition and exit. Record actor positions too. Carry the actual end state into every child, including the timeout path. At a rejoin check each incoming path separately. Show how differences resolve or keep separate coverage where the choice still matters.

| Item | At choice | Give it back | Hide it |
|---|---|---|---|
| One key | Mara, left hand, intact | Doorman, right hand, intact | Mara, inside coat pocket, intact, out of view |

Example `clip.json` for the handover. Use stable asset IDs from the approved list and independently copy the actual slot mapping from the planned request.

```json
{
  "seconds": 6,
  "prompt": "Clay animation. Mara from @Image1 stands left of the doorman from @Image2. She passes the single brass key from her left hand into his right and says, \"Keep it safe.\" Elevator hum, no music.",
  "approved_refs": {"@Image1": "mara-v2", "@Image2": "door-v1"},
  "attachments": {"@Image1": "mara-v2", "@Image2": "door-v1"},
  "beat": "Mara gives the doorman her key.",
  "visible": ["Mara", "doorman", "key in Mara left hand"],
  "image_contents": {"mara-v2": ["Mara", "key in Mara left hand"], "door-v1": ["doorman"]},
  "ending": {"key": "1 intact, doorman right hand", "blocking": "Mara left, doorman right"},
  "previous_end": {"key": "1 intact, Mara left hand", "blocking": "Mara left, doorman right"},
  "opening": {"key": "1 intact, Mara left hand", "blocking": "Mara left, doorman right"},
  "lines": [{"speaker": "Mara", "text": "Keep it safe.", "seconds": 2}]
}
```

Write `visible` from the script before selecting images. List allowed visual facts at the start, including owner, quantity and wardrobe when material. Independently inventory every attached image by asset ID in `image_contents` after looking at it. Use matching terms for identical facts. Include incidental details that could change the story. Keep this inventory with the asset across shots. Audio slots are separate. For image-free shots use an empty inventory. Record the intended `ending` and compare it with the rendered result before copying the actual state forward.

Run `python3 scripts/check_prompt.py clip.json`. Use double quotes only for dialogue. List approved lines in order with speaking time excluding pauses. For silence use an empty lines array and “No one speaks.” Use empty maps for unused references or no tracked state. For the first shot use planned starting positions as the baseline.

Review rates above three whitespace-separated words per second by reading aloud. Check pacing manually for languages without word spacing. Compare each speaker with their own quote, check silent beats, movements, handoffs, reveals and choice consequences against the approved script. The checker compares declared data and names in the prompt. It cannot inspect assets, infer ownership from prose or verify the live request. Document intentional state changes such as time jumps.

## After each take

Transcribe the raw audio independently with an available speech recognizer or by listening without the script. Save only spoken words in order as UTF-8 plain text, without timecodes or speaker labels. Keep a separate transcript per take. Run `python3 scripts/check_dialogue.py clip.json take.txt`.

Both tools return 0 for no flags, 1 for review and 2 for input errors. If execution is unavailable, perform the same checks manually and record the limitation. Never mark unavailable audio as verified silence.

The comparison ignores case and most punctuation and normalizes curly apostrophes. It flags missing, changed and extra words, including repetitions. Alignment near repeated phrases is approximate. Verify against audio before editing, especially homophones, numbers, negation, names and choice wording. Check voice identity, lip sync and captions separately.

## Repair the smallest failure

These are troubleshooting options, not measured success rates. Start with the current model’s live capabilities.

| Symptom | First repair | Verify |
|---|---|---|
| Opening starts idle | Trim to the first readable action or prompt an action already underway. | Watch the first frame muted and listen for a clipped first syllable. |
| Face or wardrobe drifts | Compare neutral and expression panels. Correct the inconsistent reference. | Check the same feature across adjacent clips. |
| Studio background leaks in | Assign appearance to the cast reference and place and light to the setting. | Compare the first wide shot to the approved location. |
| Prop duplicates or resets | Specify count, grip and exit. Cover the transfer with an insert if needed. | Step through the handoff and check every child opening. |
| Wrong line or speaker | Confirm by ear, then patch speech over a reaction if possible. | Recheck words, timing, room tone and both joins. |
| Choice feels cosmetic | Show the promised action immediately and restore its visible mark after the join. | Replay each path with buttons and captions visible. |

Log model, version, branch, time, symptom, single change, result and cost. Treat a workaround as provisional until it works repeatedly on that model. Keep the skill’s retake limits and approval gates.
