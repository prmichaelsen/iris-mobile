import Foundation
import Capacitor
import StoreKit

// IrisPurchases: StoreKit 2 for the credit packs sold in the app
// (design.iris-apple-iap~480d5261 in prmichaelsen/iris).
//
// JS side (iris client/apple-iap.ts):
//   Capacitor.Plugins.IrisPurchases.products({ ids })
//       -> { products: [{ id, displayPrice }] }
//   ...purchase({ productId, appAccountToken })
//       -> { status: "purchased" | "pending" | "cancelled", transactionId? }
//   ...unfinished()                 -> { transactionIds }
//   ...finish({ transactionId })
//
// The app grants nothing itself. The server reads each transaction from
// Apple, and the page finishes it only after the server has credited it.
// An unfinished transaction is returned again until then.
@objc(IrisPurchasesPlugin)
public class IrisPurchasesPlugin: CAPPlugin, CAPBridgedPlugin {
    public let identifier = "IrisPurchasesPlugin"
    public let jsName = "IrisPurchases"
    public let pluginMethods: [CAPPluginMethod] = [
        CAPPluginMethod(name: "products", returnType: CAPPluginReturnPromise),
        CAPPluginMethod(name: "purchase", returnType: CAPPluginReturnPromise),
        CAPPluginMethod(name: "unfinished", returnType: CAPPluginReturnPromise),
        CAPPluginMethod(name: "finish", returnType: CAPPluginReturnPromise),
    ]

    private var updates: Task<Void, Never>?

    // StoreKit wants a listener from launch. Purchases approved later stay
    // unfinished, so the page picks them up with unfinished().
    override public func load() {
        updates = Task.detached {
            for await _ in StoreKit.Transaction.updates {}
        }
    }

    deinit {
        updates?.cancel()
    }

    @objc func products(_ call: CAPPluginCall) {
        guard let ids = call.getArray("ids", String.self) else {
            call.reject("ids is required")
            return
        }
        Task {
            do {
                let products = try await Product.products(for: ids)
                call.resolve([
                    "products": products.map { ["id": $0.id, "displayPrice": $0.displayPrice] }
                ])
            } catch {
                call.reject(error.localizedDescription)
            }
        }
    }

    @objc func purchase(_ call: CAPPluginCall) {
        guard let productId = call.getString("productId"),
              let token = call.getString("appAccountToken"),
              let account = UUID(uuidString: token) else {
            call.reject("productId and appAccountToken are required")
            return
        }
        Task { @MainActor in
            do {
                guard let product = try await Product.products(for: [productId]).first else {
                    call.reject("That pack is not available in the App Store.")
                    return
                }
                switch try await product.purchase(options: [.appAccountToken(account)]) {
                case .success(let verification):
                    // The server checks the transaction with Apple.
                    let id = String(verification.unsafePayloadValue.id)
                    call.resolve(["status": "purchased", "transactionId": id])
                case .pending:
                    call.resolve(["status": "pending"])
                case .userCancelled:
                    call.resolve(["status": "cancelled"])
                @unknown default:
                    call.reject("The purchase did not go through.")
                }
            } catch {
                call.reject(error.localizedDescription)
            }
        }
    }

    @objc func unfinished(_ call: CAPPluginCall) {
        Task {
            var ids: [String] = []
            for await verification in StoreKit.Transaction.unfinished {
                ids.append(String(verification.unsafePayloadValue.id))
            }
            call.resolve(["transactionIds": ids])
        }
    }

    @objc func finish(_ call: CAPPluginCall) {
        guard let id = call.getString("transactionId") else {
            call.reject("transactionId is required")
            return
        }
        Task {
            for await verification in StoreKit.Transaction.unfinished {
                let transaction = verification.unsafePayloadValue
                if String(transaction.id) == id {
                    await transaction.finish()
                }
            }
            call.resolve()
        }
    }
}
