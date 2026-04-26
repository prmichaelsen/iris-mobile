import type { CapacitorConfig } from '@capacitor/cli';

const config: CapacitorConfig = {
  appId: 'site.askiris.app',
  appName: 'iris',
  webDir: 'www',
  server: {
    url: 'https://askiris.site',
    allowNavigation: ['askiris.site'],
    errorPath: 'error.html',
  },
  plugins: {
    SplashScreen: {
      launchAutoHide: true,
      launchShowDuration: 2000,
      backgroundColor: '#0f172a',
      showSpinner: false,
    },
    FirebaseMessaging: {
      presentationOptions: [],
    },
  },
};

export default config;
