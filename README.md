# iris-mobile

iOS app for Iris, the German/English voice-chat tutor, built with Capacitor.

> Built with [Agent Context Protocol](https://github.com/prmichaelsen/agent-context-protocol)

## What it does

An iOS app (Capacitor 8) that loads the live Iris site,
https://askiris.chat, in a native web view. Bundle ID `chat.askiris.app`.
It follows the setup of `prmichaelsen/reflect-mobile`:

- UIScene lifecycle (`SceneDelegate` + `UIApplicationSceneManifest`);
  apps built with the iOS 27 SDK crash at launch without it.
- Background audio: `UIBackgroundModes = audio` and an
  `AVAudioSession` set to playAndRecord / voiceChat before the web view
  starts, so a live voice call keeps going with the screen locked.
- No push entitlement (the App ID has no Push capability).
- Password AutoFill: `ios/App/App/App.entitlements` holds
  `webcredentials:askiris.chat` (Associated Domains is on for the App ID).
  askiris.chat serves `/.well-known/apple-app-site-association` naming
  `DFDZG3VAF2.chat.askiris.app`.
- `allowNavigation` keeps askiris.chat and Stripe Checkout / billing
  portal inside the app.

The app icon is `assets/icon-only.png`: the raised cream serif "I" on
terracotta that the originator picked (1024x1024, RGB, no alpha, square
corners; iOS applies its own mask). It is copied unchanged into
`ios/App/App/Assets.xcassets/AppIcon.appiconset/AppIcon-512@2x.png`.
The splash is rendered from Iris's `public/favicon.svg`
(`scripts/render-assets.py` writes `assets/splash*.png`), then
`npm run assets` writes the iOS asset catalog and copies the icon back
unchanged.

## Builds

Codemagic builds `main` on every push (`codemagic.yaml`, workflow
`ios`) and submits the IPA to internal TestFlight.

App Store Connect record:

| Field     | Value                  |
|-----------|------------------------|
| Name      | Iris: Language Tutor   |
| Apple ID  | 6848356927             |
| Bundle ID | chat.askiris.app       |
| SKU       | iris-mobile            |

"Iris" was taken in the App Store, so the originator named the record
"Iris: Language Tutor". The home-screen name (`CFBundleDisplayName`)
stays "Iris". TestFlight has an internal group "Internal" with access
to all builds.

## Quick Start

```bash
cd ~/.acp/projects/iris-mobile
npm install
npm run sync
npm run open:ios    # needs a Mac with Xcode + CocoaPods
```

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
└── ios/                 # iOS native code
```

## Building for Production

```bash
# Sync changes to native projects
npm run sync

# Open iOS Xcode project
npm run open:ios
```

## License

MIT

## Author

Patrick Michaelsen
