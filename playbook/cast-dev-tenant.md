<!-- Which CAST tenant/workspace the dev identity in backend/.env uses, and the 2026-11-17 reel move between tenants -->

Since 2026-11-17 the dev identity uses `DEV_TENANT_ID=b3f4d1ca-1148-4f5d-ab90-752baad34aa2`, which is CAST workspace `4512d7c7-55db-4779-8d87-6dc669d5b695` with brand "Primary Brand" `80fdcf5d-…`. DEV_USER_ID, email, name and DEV_TENANT_NAME were left as they were, at the user's choice. Before that it was tenant `a40583ec-…`, workspace `7f31cdcc-…`.

That day every reel row moved from the old workspace to the new one, keeping ids and timestamps: `reel_project`, `reel_asset`, `reel_clip`, `reel_generation_jobs` and `custom_reel`, 153 rows in all. Episodes, scripts, settings, cloned voices and integrations stayed with the old tenant. The old tenant's clones `piyush` and `kartikey` are still there, so old lip-sync jobs that used them can't be re-voiced from the new tenant.

**Why:** Reel Lab project ids in other memories, e.g. [tct-teeth-whitening-reel](../clients/TCT/_notes/tct-teeth-whitening-reel.md) and [trsch-tiru-intro-video](../clients/trsh/_notes/trsch-tiru-intro-video.md), now live in the new workspace. Credits are billed by tenant id, so dev generations now draw on the b3f4d1ca wallet.

**How to apply:** look for reels under workspace `4512d7c7…`. This DB is likely production; see [cast-dev-shares-production](../playbook/cast-dev-shares-production.md).
