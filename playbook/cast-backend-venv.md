<!-- CAST's dependencies live in backend/venv; plain `python` on this machine is the bare Windows Store 3.12 -->

Run CAST's Python with `backend/venv/Scripts/python.exe`. Plain `python`, in both Bash and PowerShell, is the Windows Store 3.12 with no project packages, so importing anything that needs dotenv or moviepy fails. Modules with no third-party imports, like `services/llm_catalog.py`, still load under it, which makes the problem easy to miss. Related: [cast-env-file-handling](../playbook/cast-env-file-handling.md).
