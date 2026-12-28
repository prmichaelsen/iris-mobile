import Capacitor

class MyViewController: CAPBridgeViewController {
    override open func capacitorDidLoad() {
        // IrisPurchases is in the app target, not an npm package, so
        // Capacitor does not find it itself: register it here. The page
        // sees it as Capacitor.Plugins.IrisPurchases.
        bridge?.registerPluginInstance(IrisPurchasesPlugin())
    }
}
