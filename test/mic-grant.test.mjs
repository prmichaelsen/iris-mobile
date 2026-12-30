/* @scry.entry
id: code.iris-mobile-mic-grant-test~dbd03eb6
kind: code
status: active
weight: 0.6
tags: ["topic:iris", "iris", "topic:microphone", "microphone", "topic:ios", "ios", "topic:testing", "testing"]
summary: >
  The iPhone app needs no code of its own to stop a second microphone
  prompt: Capacitor's WKUIDelegate grants capture to the page from
  server.url. This test fails if a Capacitor upgrade, a config change or
  app code would break that. Also: requestMediaCapturePermissionFor,
  WKWebView microphone, asked again every launch.
rationale: >
  On 2026-12-30 a missing delegate was suspected; the grant is in the
  Capacitor dependency, where an upgrade can change it unseen.
applies: >
  upgrading @capacitor/ios, changing server.url, adding a web view
  delegate, debugging a repeat microphone prompt in the Iris app
seeded_questions:
  - "Why does the Iris app not implement requestMediaCapturePermissionFor?"
  - "capacitor microphone grant test"
@scry.entry.end */
// Run: npm ci && npm test
import { test } from 'node:test'
import assert from 'node:assert/strict'
import { readFileSync, readdirSync } from 'node:fs'

const read = (p) => readFileSync(new URL(`../${p}`, import.meta.url), 'utf8')

test('the web view loads https://askiris.chat, the origin Capacitor grants', () => {
  assert.match(read('capacitor.config.ts'), /url: 'https:\/\/askiris\.chat',/)
})

test("Capacitor grants the app's own origin without asking", () => {
  const src = read('node_modules/@capacitor/ios/Capacitor/Capacitor/WebViewDelegationHandler.swift')
  const at = src.indexOf('requestMediaCapturePermissionFor')
  assert.ok(at > 0, 'no media capture delegate: WebKit would ask on every launch')
  assert.match(src.slice(at, at + 500), /decisionHandler\(isTrusted\(frame\.securityOrigin\) \? \.grant : \.prompt\)/)
  assert.match(src, /func isTrusted\([\s\S]{0,400}config\.serverURL|func isTrusted\([\s\S]{0,400}appURLs\(/)
})

test('the app does not replace that delegate, and states why it uses the mic', () => {
  for (const f of readdirSync(new URL('../ios/App/App', import.meta.url)).filter((n) => n.endsWith('.swift'))) {
    assert.doesNotMatch(read(`ios/App/App/${f}`), /uiDelegate\s*=/, f)
  }
  assert.match(read('ios/App/App/Info.plist'), /NSMicrophoneUsageDescription/)
})
