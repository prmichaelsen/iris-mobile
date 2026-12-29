# App Review Information: how to test Iris

For the "Sign-In Required" and "Notes" fields in App Store Connect.

## Demo account

- User name: appreview@askiris.chat
- Password: kept in the reflect secret `iris.reviewer_password`, entered in
  App Store Connect only, never committed
- The account is confirmed, holds about 101,000 credits and cannot be
  deleted.
- Verified 2026-12-29: it signs in on askiris.chat and completes a voice
  turn. Sign-in on the iPhone build is still to be checked on a device.

## Notes to paste

Iris is a German tutor you talk to.

1. Sign in with the demo account.
2. Press "hold to talk". The first time, the app explains which AI
   providers process your speech and text; press Accept, then allow the
   microphone.
3. Hold the button, say a sentence (for example "Hallo, wie geht's?") and
   release. Iris answers out loud.
4. "go live" starts a hands-free conversation. It keeps running with the
   phone locked, which is why the app uses background audio.
5. Tap a German word to see its meaning.
6. Account deletion is under the "..." menu, Settings, Delete account. The
   demo account is protected so it stays usable; to try deletion, create a
   new account and confirm its email.
