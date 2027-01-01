# Before uploading a cut

Keep the project media inventory with the edit. Record each verified media ID,
byte count and SHA-256 of the actual uploaded file. Check that the ID still
resolves in this project before including it. If the service supplies a
different hash format, hash the downloaded bytes. Reconcile older uploads
before assuming a clip is new. Leave signed URLs and credentials out of logs.

Run `python3 scripts/plan_uploads.py manifest.json` from the skill directory.
Clip paths are relative to the manifest. This example starts with an empty
inventory. Each entry in verifiedMedia needs projectId, mediaId, sha256 and bytes.

```json
{
  "projectId": "example",
  "verifiedMedia": [],
  "clips": {"intro": "opening.mp4", "left": "a.mp4", "right": "b.mp4"},
  "freeBytes": 20000000,
  "reviewReserveBytes": 6000000
}
```

Use measured free space. Estimate the review reserve from prior render sizes
and the number of paths needing review. Add room for other pending jobs. If
space is unknown, keep editing locally until verified. Exit 1 means a shortfall,
2 means invalid input. An exit of 0 only confirms the estimate fits.

Play the assembled local choices with captions and sound. Fix issues before
uploading. Upload each unique file once and assign its ID to all listed slots.
Check the returned bytes and refresh the inventory. Caption, timing and button
edits alone can reuse the original video. Verify the saved revision and playback.

A panel watch may save a full path video against the account allowance. Keep
review evidence with the revision, ordered media hashes, choices, timing,
captions and panel settings. Reuse valid evidence only when all inputs and
the revision match. Review both paths after a shared opening changes. Never
reroll unchanged cuts to get a passing score. Hold release until every path
clears the full audiovisual review.

Mark intermediate renders for supported retention cleanup. Protect source
takes, published paths, external links, review evidence, holds and revision
history. An unused file in the latest cut may still be required elsewhere.
Trash does not immediately free quota. Only the creator can permanently
delete a project from Trash. Never bypass this through database commands.
