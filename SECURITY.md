# Security policy

## Supported disclosure

Please do not publish exploitable vulnerabilities, API keys, passwords, session tokens, private keys, personal browser data, or private user files in public issues.

For a suspected vulnerability, contact the repository maintainer privately through GitHub. Include the affected component, impact, reproduction steps, and a suggested mitigation. Avoid attaching real credentials or personal data.

## Current security boundaries

ULTRON can interact with a user's desktop, files, browser sessions, microphone, and external AI services. Treat it as privileged software.

- Run it as a standard user, never as administrator/root unless a specific reviewed feature requires it.
- Keep API keys and local memory out of Git.
- Keep the dashboard bound to localhost unless a reviewed TLS-protected LAN configuration is intentionally enabled.
- Do not use a personal browser profile for automation; use a dedicated profile with no sensitive sessions.
- Do not allow generated code to run with access to personal files or credentials.
- Review every file, shell command, dependency, and destructive action before approval.

## Reporting

Please report security issues privately to the repository maintainer. A public issue is appropriate only after the issue has been triaged and disclosure is coordinated.
