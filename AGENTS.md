# Agent working notes — soldersight monorepo

## Git push authentication

- The keychain git-credential flow is unreliable in non-interactive shells; use the gh keyring instead.
- Only the **sneldao** GitHub account has push access to `sneldao/soldersight` (`thisyearnofear` and `udirobert` are both denied).
- Push with: `git push "https://x-access-token:$(gh auth token --user sneldao)@github.com/sneldao/soldersight.git" HEAD:main` — this does not print or persist the token and does not depend on which gh account is active.
- If `gh auth token --user sneldao` fails, run `gh auth switch --user sneldao` first or ask the user.

## Verification

- Pre-commit hooks (ruff, secret detection, whitespace) run on commit; if they modify files, re-stage and retry.
- u1-printsight selftest: `python3 u1-printsight/selftest.py` (see u1-printsight/README.md for evidence verification commands).
