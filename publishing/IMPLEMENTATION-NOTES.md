# Implementation notes and constraints

- The current scaffold is text-post only. PDF/document upload and image/carousel publishing are separate media-upload work and are not enabled yet.
- Posting as a member requires LinkedIn app access, the `w_member_social` permission, and a valid OAuth token. Metricool credentials do not substitute for this.
- GitHub Actions scheduled workflows run from the default branch and may be delayed; they are not guaranteed to run at an exact minute.
- Repository secrets must be configured in GitHub Settings → Secrets and variables → Actions.
- Never commit API keys, OAuth tokens, refresh tokens, passwords, or personal credentials.
- OpenAI API usage, if later added for automated drafting or review, is billed separately from a ChatGPT subscription. It is not required for the basic deterministic scheduler.
- This scaffold does not claim that an independent reviewer has approved any queued content.

Official references:
- LinkedIn Posts API: https://learn.microsoft.com/en-us/linkedin/marketing/community-management/shares/posts-api
- GitHub schedule event: https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows
- GitHub Actions billing: https://docs.github.com/en/billing/concepts/product-billing/github-actions
