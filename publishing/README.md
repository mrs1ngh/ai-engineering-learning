# Publishing pipeline

GitHub Actions is intended to replace the Metricool trial as the long-term scheduler. It will use the official LinkedIn API after the member app is authorized.

## Required repository secrets
- `LINKEDIN_ACCESS_TOKEN`: OAuth token with `w_member_social`.
- `LINKEDIN_AUTHOR_URN`: authenticated member URN.
- `LINKEDIN_VERSION`: supported API version in `YYYYMM` format.

Never put tokens in source files, commits, workflow logs, or issue comments.

## Queue format
Place one JSON file per post in `queue/`. Required fields:
- `status`: must equal `approved`.
- `id`: stable unique identifier.
- `commentary`: final LinkedIn post text.
- `source_url`: permanent lesson URL.
- `scheduled_for`: ISO-8601 time with offset.

The initial pipeline is deliberately fail-closed: draft or unreviewed entries must never publish. A separate reviewer step must verify technical accuracy, completeness, readability, source links/attribution, originality claims, and account-safe boundaries before a human/operator marks an item approved. No automatic approval is configured.

## Schedule
The workflow is configured for Monday, Wednesday, Friday, and Sunday at 08:17 Asia/Kolkata (02:47 UTC). GitHub scheduled runs can be delayed. Monitor the Actions tab and failed runs.

## Activation checklist
1. Create and authorize the LinkedIn Developer App with member posting permission.
2. Add the three repository secrets above using GitHub Settings → Secrets and variables → Actions.
3. Test with a deliberately unapproved queue entry (it must skip).
4. Test an approved post only after reviewing the exact text and target account.
5. Confirm the resulting LinkedIn post and publication receipt before relying on the schedule.
