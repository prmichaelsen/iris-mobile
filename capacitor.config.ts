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
    // Iris's page background (manifest theme_color).
    backgroundColor: '#1b1a18',
  },
  plugins: {
    SplashScreen: {
      launchAutoHide: true,
      launchShowDuration: 1500,
      backgroundColor: '#1b1a18',
      showSpinner: false,
    },
  },
};

export default config;
