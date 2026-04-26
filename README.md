# iris-mobile

Mobile app wrapper for iris bilingual voice chat using Capacitor — write once, deploy to Android and iOS.

> Built with [Agent Context Protocol](https://github.com/prmichaelsen/agent-context-protocol)

## What it does

Wraps the iris web app (https://askiris.site) as a native iOS and Android application. Single codebase, cross-platform deployment via Capacitor.

## Quick Start

```bash
cd ~/.acp/projects/iris-mobile
npm install
npm run sync
npm run open:ios    # or open:android
```

## Features

- Write once, deploy to Android and iOS
- Wraps iris bilingual voice chat web app
- Native mobile experience via Capacitor
- Firebase Cloud Messaging for push notifications
- Custom splash screen

## Development

This project uses the Agent Context Protocol for development:

- `@acp.init` - Initialize agent context
- `@acp.proceed` - Continue with next task
- `@acp.status` - Check project status
- `@acp.plan` - Plan milestones and tasks

See [AGENT.md](./AGENT.md) for complete ACP documentation.

## Project Structure

```
iris-mobile/
├── AGENT.md              # ACP methodology
├── README.md             # This file
├── package.json          # Dependencies
├── capacitor.config.ts   # Capacitor configuration
├── agent/                # ACP directory
│   ├── design/          # Design documents
│   ├── milestones/      # Project milestones
│   ├── tasks/           # Task breakdown
│   ├── patterns/        # Architectural patterns
│   └── progress.yaml    # Progress tracking
├── www/                 # Capacitor web directory
├── android/             # Android native code
└── ios/                 # iOS native code
```

## Building for Production

```bash
# Sync changes to native projects
npm run sync

# Open iOS Xcode project
npm run open:ios

# Open Android Studio project
npm run open:android
```

## License

MIT

## Author

Patrick Michaelsen
