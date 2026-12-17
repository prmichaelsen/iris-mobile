import type { CapacitorConfig } from '@capacitor/cli';

const config: CapacitorConfig = {
  appId: 'chat.askiris.app',
  appName: 'Iris',
  webDir: 'www',
  server: {
    // Load the live site. Iris logs in with email + password on the
    // same origin (cookie session), so login stays in the WebView.
    url: 'https://askiris.chat',
    // Navigations to these hosts stay inside the WebView; anything else
    // opens in Safari. Stripe Checkout and the billing portal are here so
    // their redirect back to askiris.chat returns into the app, not Safari.
    // fetch/WebSocket/WebRTC (ElevenLabs live voice) are not navigations
    // and need no entry.
    allowNavigation: [
      'askiris.chat',
      'checkout.stripe.com',
      'billing.stripe.com',
    ],
    errorPath: 'error.html',
  },
  ios: {
    allowsLinkPreview: false,
    // Mid terracotta of the app icon's gradient, so nothing dark shows
    // before or after the launch screen (scripts/render-launch-screen.py
    // prints it). The web page's own #1b1a18 takes over once it loads.
    backgroundColor: '#c27556',
  },
  plugins: {
    SplashScreen: {
      launchAutoHide: true,
      launchShowDuration: 1500,
      backgroundColor: '#c27556',
      showSpinner: false,
    },
  },
};

export default config;
