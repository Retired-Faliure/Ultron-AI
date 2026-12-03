# Privacy and data-flow notes

ULTRON is a desktop agent, not an offline-only application. Review these data flows before enabling features:

- **Gemini features:** prompts, selected file contents, and any screen images sent for visual understanding may be transmitted to Google services using the configured API key.
- **Wake-word listener:** the supplied speech-recognition path uses Google's Web Speech recognition service. Captured audio may leave the device for recognition. Do not treat this as an offline wake-word engine.
- **Browser automation:** ULTRON uses a dedicated profile under the user's home directory. Keep it separate from personal browser profiles and do not sign into sensitive accounts unless that is an intentional, reviewed workflow.
- **File operations:** file tools can read, write, move, and trash content under the user's home directory. Confirm high-impact operations and review paths.
- **Remote dashboard:** disabled for LAN by default. Localhost sessions are still privileged local interfaces; do not expose the dashboard publicly.
- **Memory:** memory and reminder data are stored locally. Keep runtime files out of version control and back them up only through a trusted process.

Before using ULTRON with confidential material, inspect the active model provider, speech backend, browser profile, and tool permissions. This document describes known code paths, not a complete privacy audit.
