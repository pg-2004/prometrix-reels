<!-- How to inspect CAST's backend/.env without printing secrets; some lines use `KEY = value` with spaces -->

To list keys in `backend/.env`, use a filter that can only output the key name: `grep -oE '^[[:space:]]*[A-Za-z_][A-Za-z0-9_]*[[:space:]]*='`. To read values, go through an explicit allow-list of non-secret names, or print set/empty booleans. Never use `sed` substitutions on it, and don't write its contents to temp files.

**Why:** on 2026-11-02 a `sed 's/^KEY=.*/KEY/'` filter passed the `AWS_* = value` lines through unchanged, because they have spaces around `=`. That printed the real AWS key pair into the session and saved it to a temp file. A substitution leaves non-matching lines intact, so it fails open.

**How to apply:** treat "the filter didn't match" as "the secret gets printed", and pick tools that output nothing on no match. If a value does leak, say so at once, delete any copy, and tell the user to rotate it. See also [cast-backend-venv](../playbook/cast-backend-venv.md).
