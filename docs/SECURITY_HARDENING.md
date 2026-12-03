# Security hardening and release gates

## Threat model

ULTRON is a desktop agent with access to user files, browser automation, input simulation, microphone/audio, API credentials, and optional network services. A prompt-injection or compromised model response must not automatically become trusted code or a privileged operating-system action.

## Applied in this repository

- Secrets, local configuration, runtime memory, browser profiles, generated projects, and TLS private keys are ignored by Git.
- Private key and certificate files from the source archive are intentionally excluded.
- The dashboard binds to loopback by default; LAN binding requires an explicit environment opt-in and TLS files.
- Dashboard startup no longer modifies host firewall rules or network profile settings.
- Destructive file operations require an explicit confirmation flag at the tool boundary.
- Developer-agent execution and dependency installation are disabled unless explicitly opted in.
- The original setup downloader is replaced with a local, predictable environment setup flow.

## Remaining work before a remote dashboard release

- Replace legacy AES-CBC application-level encryption with authenticated encryption (for example AES-GCM) and a reviewed key exchange.
- Replace short pairing PINs with high-entropy, single-use pairing tokens, strict attempt limits, and server-side expiry.
- Add CSRF/origin protections, upload content validation, upload quotas, and explicit upload authentication.
- Add per-session expiry, revocation, secure cookie handling, and audit events.
- Ensure WebSocket authentication does not put credentials in query strings.
- Add tests for brute-force attempts, replay, malformed payloads, path traversal, symlinks, oversized uploads, and session revocation.

## Remaining work before autonomous developer tools are enabled

- Execute generated code only in a disposable VM/container with restricted filesystem access, no ambient credentials, network egress controls, CPU/memory/time limits, and a non-privileged account.
- Validate project file paths against traversal and symlink escapes.
- Require human approval for dependency installation, process execution, and file overwrites.
- Never describe a working directory or subprocess timeout as a sandbox.

## Remaining work before general release

- Build a tested dependency lock and supported Python/OS matrix.
- Add unit, integration, and security tests with CI.
- Add structured logging with secret redaction.
- Review all external network requests and microphone/camera data flows.
- Confirm original author attribution and license.
- Run Windows GUI/audio/browser integration tests and document known limitations.

A static source review is not a penetration test. The application has not yet been runtime-tested in this environment.
