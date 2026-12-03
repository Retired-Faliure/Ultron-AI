# ULTRON engineering roadmap

This roadmap separates completed repository preparation from work that still needs implementation and validation.

## Phase 1 — Source baseline and repository hygiene

- [x] Import the supplied Python application modules and configuration example.
- [x] Exclude private TLS keys/certificates and local API-key configuration.
- [x] Replace upstream downloader behavior with a local virtual-environment setup.
- [x] Add project notice, security policy, privacy notes, and architecture overview.
- [x] Remove the global subprocess monkey patch.
- [x] Isolate browser automation from personal browser profiles.
- [x] Default the dashboard to loopback and stop automatic firewall changes.
- [x] Add pairing attempt throttling and confirmation gates for destructive file actions.
- [x] Disable generated-code execution and package installation by default.
- [x] Add Python compile and unit-test CI.

## Phase 2 — Runtime validation

- [ ] Install and launch on a clean Windows 11 machine.
- [ ] Validate Python 3.11 dependency installation and produce a lock file.
- [ ] Test UI startup, shutdown, and error recovery.
- [ ] Test microphone permissions, wake-word behavior, speech recognition, and TTS.
- [ ] Test browser automation with the dedicated ULTRON profile.
- [ ] Test file operations, path traversal, symlinks, overwrite refusal, and confirmation behavior.
- [ ] Test dashboard pairing, command submission, session revocation, uploads, and TLS.
- [ ] Add integration tests using mocked Gemini responses and mocked OS operations.

## Phase 3 — Security architecture

- [ ] Replace legacy AES-CBC with authenticated encryption and a reviewed key exchange.
- [ ] Remove credentials from query strings and use short-lived, revocable sessions.
- [ ] Add CSRF/origin checks, upload validation, size limits, and WebSocket authentication.
- [ ] Add a permission broker with explicit risk levels for every side-effecting tool.
- [ ] Add audit logs with secret redaction.
- [ ] Run generated code only in a disposable restricted VM/container; a project folder is not a sandbox.
- [ ] Add dependency and static-analysis scanning to CI.

## Phase 4 — Architecture modernization

- [ ] Introduce typed configuration and schema validation.
- [ ] Separate orchestration, provider clients, tool registry, permissions, memory, and UI interfaces.
- [ ] Convert tools to typed request/response contracts.
- [ ] Add cancellation, deadlines, retries, and bounded concurrency.
- [ ] Add provider abstraction and offline/local-model adapter interfaces.
- [ ] Add structured memory with explicit retention and deletion controls.

## Phase 5 — Product quality and release

- [ ] Improve dashboard live status and event streaming.
- [ ] Add installer/package build and signed release process.
- [ ] Document supported OS/Python combinations and optional feature groups.
- [ ] Add screenshots, architecture diagrams, demos, and troubleshooting guides.
- [ ] Confirm original author attribution and choose a license with the original author.
- [ ] Complete a security review before enabling LAN access or autonomous code execution by default.

## Release rule

A feature is not considered complete merely because it compiles. Mark it complete only after automated tests and the relevant manual integration checks pass.
