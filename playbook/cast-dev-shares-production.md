<!-- backend/.env likely reaches CAST's production Postgres and uses production S3 buckets, AWS key and Prometrix; don't treat it as a local sandbox -->

As of 2026-11-02, `backend/.env` and `backend/.env.prod` have the same POSTGRES_DB, USER, PASSWORD and PORT. `.env` reaches the host by public IP and `.env.prod` uses localhost, so `.env` very likely points at the production database. The user hasn't confirmed this. All four S3 bucket settings, the AWS key pair, PROMETRIX_API_URL and CAST_SERVICE_TOKEN are identical in both files.

**Why:** I called this the "local DB" for weeks, and my migration 063 dry run connected to it (temp tables only, nothing persisted). "Local" claims and test data may really be production.

**How to apply:** treat the `.env` database as production until the user says otherwise. Use a session temp table or a rollback-only transaction for any write, don't call it local, and ask before running data-changing tests. Compare the two files only as described in [cast-env-file-handling](../playbook/cast-env-file-handling.md). `main.py` calls a bare `load_dotenv()`, so the server must name the file `.env`.
