import UIKit
import Capacitor

// UIScene lifecycle: required when built with the iOS 27 SDK; without it
// the app is terminated at launch (reflect-mobile TestFlight build 20).
class SceneDelegate: UIResponder, UIWindowSceneDelegate {
    var window: UIWindow?

    func scene(_ scene: UIScene, willConnectTo session: UISceneSession, options connectionOptions: UIScene.ConnectionOptions) {
        // Info.plist sets UISceneStoryboardFile = Main, so UIKit has already
        // created the window and loaded the bridge view controller from the
        // storyboard. Creating a second window here would start a second
        // web view. Forward only, as reflect-mobile does.
        SceneDelegateProxy.shared.scene(scene, willConnectTo: session, options: connectionOptions)
    }

    func scene(_ scene: UIScene, openURLContexts URLContexts: Set<UIOpenURLContext>) {
        SceneDelegateProxy.shared.scene(scene, openURLContexts: URLContexts)
    }

    func scene(_ scene: UIScene, continue userActivity: NSUserActivity) {
        SceneDelegateProxy.shared.scene(scene, continue: userActivity)
    }
}
