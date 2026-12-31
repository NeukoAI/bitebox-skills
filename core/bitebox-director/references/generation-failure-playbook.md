# Generation checks and repairs

Use Python 3.9+ from the skill directory. Keep one local JSON file per clip and branch. This is a production note. Send only the prompt and the actual assets to the model.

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
  "previous_end": {"key": "1 intact, Mara left hand", "blocking": "Mara left, doorman right"},
  "opening": {"key": "1 intact, Mara left hand", "blocking": "Mara left, doorman right"},
  "lines": [{"speaker": "Mara", "text": "Keep it safe.", "seconds": 2}]
}
```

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
