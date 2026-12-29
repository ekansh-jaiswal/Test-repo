# Cross-provider coverage test fixture

8 Python source files under `src/`, each containing one deliberate,
well-known vulnerability class. Used to verify that a code review
produces the same file count and KB size, and finds the same bugs,
across GitLab, GitHub and Bitbucket.

| File | Bug | CWE |
|---|---|---|
| src/login.py | SQL injection via string concatenation | CWE-89 |
| src/config.py | Hardcoded AWS key + DB credentials | CWE-798 |
| src/run_command.py | OS command injection via os.system | CWE-78 |
| src/file_server.py | Path traversal via unsanitized filename | CWE-22 |
| src/render.py | XSS via unescaped string built into a template | CWE-79 |
| src/session_cache.py | Insecure deserialization via pickle.loads | CWE-502 |
| src/auth_token.py | Weak hash (MD5) used for password verification | CWE-327 |
| src/fetch_preview.py | SSRF via unrestricted requests.get on user URL | CWE-918 |

Expect: 8 analyzable source files, 8 confirmed findings (one per file),
run 2-3 times per provider before treating a missing finding as a fail.
