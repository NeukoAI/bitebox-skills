# Release, recovery and measurement

A project stays private until the creator publishes it in Bitebox. Use these instructions only when the publish tools are offered. With `data.privateAuthor === true` skip all release actions.

## Check privately

A readiness question authorizes checks only. Verify the exact project and ordered file revisions, including any earlier episodes already live. Read `publish_copy_get`. On a request to edit the release page, use `publish_copy_set` or `publish_images_set` for specified changes, then read back. Confirm the intended audience and permissions for public use of the media before requesting a release.

Validate and play the saved versions. Send `projectId` to `publish_check` with that exact `path` and `revisionId`, or an ordered `files` array of `{path,revisionId}` entries. This records a private report. Explain blocking routes, missing media and warnings. Keep the draft private if any required check fails.

## Request an approval

Only an explicit release request and a `publish: confirm` grant allow `publish_request`. Never use direct publication access. Show the ordered cuts, saved page text and images, visibility and expected public effect first. Recheck versions and copy. Before a release or rollback read `publish_status` for existing pending requests. Get explicit permission before replacing one. Stop on any unapproved change. Use the same `projectId` and checked `path` and `revisionId` or ordered `files` in `publish_request`. Preserve the returned `pendingId`.

Match the project, `pendingId`, ordered file revisions and page copy against the request before sharing the returned signed-in `approvalUrl`. The link must open this project with the exact `pendingId`. If missing or mismatched, refresh `publish_status({projectId,pendingId})` and stop unless the same pending request and link are verified. In Canvas, **Watch** shows the requested revision. **Open** shows the current draft. Only the creator chooses **Publish** or **Not now**. Never click or automate that decision.

After a lost reply reconcile open requests before retrying. Reconnect with `publish_status({projectId,pendingId})`. Report pending, publishing, canceled or expired accurately. A canceled or expired request ends this attempt. Only a published receipt proves publication. Compare it to the intended revisions, give the returned public page and state whether a signed-out visit and playback were actually verified.

## Recover or inspect

- Undo changes the private file. A confirmed rollback republishes one earlier file with current page text and images. Identify the published receipt and rerun checks. For an explicit rollback use `publish_rollback` with `projectId`, `path` and `revisionId`, apply the same creator approval checks and verify the receipt. For an entire series review the complete ordered list and current page copy as a new release.
- Read `publish_embed_get` for current eligibility. `publish_embed_set` changes live access immediately. Require a separate explicit instruction naming the project and desired setting, and appropriate permission. Confirm the resulting state.
- For performance use `analytics_paths` and `performance_series` only as available. State the time range, population, denominator and aggregation limits. Separate viewer outcomes from test simulations. Missing or suppressed data is unknown. Avoid identifying viewers or claiming a change caused a result.
- On service failure, reread `workspace_context` and the last saved state when allowed. Give a safe support reference, last verified revision and an authenticated Canvas route if available. Keep diagnostics free of credentials, grant details, signed URLs, prompts and media. Never send a report on the creator's behalf without authorization.
