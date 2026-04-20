---
title: "project architecture document review"
date: 2026-03-20
scope: host
phase: 01-scaffold
source: specstory
prompts: 10
---

# project architecture document review

> 来源：`specstory`　·　共 10 条用户提示词。 已按照仓库脱敏规则去除路径 / 凭据 / 邮箱 / 手机号等敏感信息。

## Prompt 1

```text
@classweave-docs/project_architecture.md 请检查有什么不合理以及不明白的，作为开发。
```

## Prompt 2

```text
1. 请从@classweave-host 这里获取
2. Bridge改成待定开发，先不做跑通苹果端
3. 不需要这两个了
4、5、6.按照你说的
7. 断线超过1分钟没有心跳可行不？需要presence.update
8. 是遗漏了
9. Session能否按照用户设置的用户名来。不支持多个session。host重启后，需要重新hello
10. 你给一个方案，尽量自动。
11. 单Bridge
12. 取消分片，不考虑数据很大的问题，幻灯片不传内容。
13. 你来决定
14. 按照你说的
15. 16. 目前我们只分成2个Phase 苹果端和安卓部分，请对应修改文件。

幻灯片是这样的，当老师打开文件后（或者现在有打开的ppt文件），提示是否分发同步给学生显示（改成更友好的询问），确定后调用苹果自动化使用powerpoint导出ppt上传到阿里云OSS ，随后发送oss链接给学生。同时使用md5，防止重复上传。演示的时候分发给学生打开pdf，同步切换到老师ppt的页面。学生允许发弹幕提问。
```

## Prompt 3

```text
Implement the plan as specified, it is attached for your reference. Do NOT edit the plan file itself.

To-do's from the plan have already been created. Do not create them again. Mark them as in_progress as you work, starting with the first one. Don't stop until you have completed all the to-dos.
```

## Prompt 4

```text
改成 swift 6
```

## Prompt 5

```text
@classweave-host 需要继续开发这部分，请给我一个让claude code 执行的提示词，我已经给claude code这两个文件。
@~/Downloads/1773999947260.txt OSS使用 Alibaba Cloud OSS SDK for Swift v2，仓库是mem-mi-classweave，上海区域。
保留现有的UI。
画板模式可以调出一个全屏的白板，老师也能操作。
```

## Prompt 6

```text
改成英文提示词，但是界面要标注需要中文
```

## Prompt 7

```text
ontext
ClassWeave Host currently has a working UI shell with MPC connectivity, PowerPoint monitoring, and a danmaku overlay system. However, all MPC communication is plain-text, there's no protocol envelope, no session management, no authoritative state stores, no heartbeat, no sync, no OSS upload, and no whiteboard canvas. This plan implements the full Phase 1 protocol layer as defined in protocol.md, transforming the POC into a functional classroom collaboration host.

File Organization
New subdirectories under ClassWeaveHost/ClassWeaveHost/:
Protocol/
    EnvelopeTypes.swift       -- Envelope struct, AnyCodableValue, all supporting types
    MessageFactory.swift      -- Static builders for host-originated messages

Session/
    ClientRegistry.swift      -- deviceId → ClientRecord map
    SessionManager.swift      -- session.hello/welcome, presence, heartbeat timeout
    HeartbeatManager.swift    -- Timer-based ping timeout tracking

StateStores/
    SceneStateStore.swift     -- mode + sceneVersion
    DeckStateStore.swift      -- slide state + deckVersion, bridges PPT monitor
    WhiteboardStateStore.swift -- pages/elements + wbVersion
    DeduplicationCache.swift  -- LRU msgId cache

Services/
    CommandDispatcher.swift   -- Parse envelope, route to stores, return responses
    SyncManager.swift         -- Handle sync.request → return domain full
    OSSConfig.swift           -- OSS credentials (standalone for easy swap to STS)
    OSSUploadService.swift    -- PDF export + Alibaba Cloud OSS upload

Views/Whiteboard/
    WhiteboardPanel.swift           -- NSPanel (accepts mouse events, unlike OverlayPanel)
    WhiteboardWindowController.swift -- Lifecycle management
    WhiteboardCanvasView.swift      -- NSView for drawing + element rendering
    WhiteboardToolbar.swift         -- SwiftUI toolbar with Chinese labels
Modified existing files:

MPCHostManager.swift — add onDataReceived, send(data:toPeers:), peer(forDisplayName:), onPeerStateChanged
ClassWeaveHostApp.swift — wire new services
ViewModels/HostViewModel.swift — integrate new state stores and session manager
Models/HostModels.swift — add PeerDevice.username, PeerDevice.deviceId field


Step 1: Protocol Model Layer
Files: Protocol/EnvelopeTypes.swift, Protocol/MessageFactory.swift
Envelope (Codable)
swiftstruct Envelope: Codable, Sendable {
    let v: Int                              // always 1
    let msgId: String                       // unique ID
    let ts: Int64                           // Unix ms
    let sessionId: String?
    let kind: Kind
    let domain: Domain
    let action: String                      // free string per registry
    let sender: Participant?
    let origin: Participant?
    let target: Target?
    let relay: Relay?
    let delivery: Delivery?
    let seq: Int?
    let ackOf: String?
    let state: StateVersion?
    let payload: [String: AnyCodableValue]?
}
Enums
swiftenum Kind: String, Codable, Sendable {
    case cmd
    case stateFull = "state.full"
    case stateDelta = "state.delta"
    case ack, error, event
}
enum Domain: String, Codable, Sendable { case system, scene, deck, wb }
enum Role: String, Codable, Sendable { case host, ios, bridge, android }
enum TargetType: String, Codable, Sendable { case host, device, all_clients, ios_clients, android_clients }
enum QoS: String, Codable, Sendable { case ack, realtime }
enum SyncMode: String, Codable, Sendable { case event, full, delta, repair }
Supporting types
swiftstruct Participant: Codable, Sendable { let role: Role; let deviceId: String; let platform: String? }
struct Target: Codable, Sendable { let type: TargetType; let deviceId: String? }
struct Relay: Codable, Sendable { let viaBridge: Bool?; let bridgeId: String?; let hop: Int? }
struct Delivery: Codable, Sendable { let qos: QoS; let sync: SyncMode }
struct StateVersion: Codable, Sendable { let domainVersion: Int?; let baseVersion: Int? }
AnyCodableValue
Recursive enum wrapping JSON primitives — avoids third-party dependency. With typed dictionary accessors (.string(_:), .int(_:), .bool(_:), etc.).
MessageFactory
Static builders for host-originated messages. Each method auto-generates msgId (UUID-based) and ts:

sessionWelcome(...), presenceUpdate(...), heartbeatPong(...)
sceneModeChanged(...), sceneFull(...)
deckDelta(...), deckFull(...)
wbDelta(...), wbFull(...)
ack(for:domainVersion:baseVersion:), error(for:code:message:)

Design decision: Payload is [String: AnyCodableValue]? (not typed enums). Inbound client payloads are read via dictionary accessors for lenient parsing. Outbound payloads are built from typed helpers in MessageFactory. This avoids a massive Codable switch for 35+ message types.

Step 2: MPCHostManager Refactor
File: MPCHostManager.swift
Minimal changes — preserve all connection logic:

Add new callback alongside existing one:

swift   var onDataReceived: ((Data, MCPeerID) -> Void)?
In didReceive data:fromPeer:, call onDataReceived?(data, peerID) first. If set, skip plain-text handling. If not set, fall back to existing text decode + onMessageReceived for backward compat.

Add targeted send:

swift   func send(data: Data, toPeers peers: [MCPeerID], reliable: Bool = true)
   func send(data: Data, toPeer peer: MCPeerID, reliable: Bool = true)

Add peer lookup:

swift   func peer(forDisplayName name: String) -> MCPeerID?
Searches session?.connectedPeers.

Add peer state callback:

swift   var onPeerStateChanged: ((MCPeerID, MCSessionState) -> Void)?
Called from existing session(_:peer:didChange:).

Step 3: Session Layer
Files: Session/ClientRegistry.swift, Session/HeartbeatManager.swift, Session/SessionManager.swift
ClientRegistry
swift@MainActor final class ClientRegistry: ObservableObject {
    struct ClientRecord {
        let deviceId: String
        let username: String
        let role: Role
        let peerID: MCPeerID?
        var capabilities: [String: Bool]
        var online: Bool
        var lastHeartbeat: Date
    }
    @Published var clients: [String: ClientRecord] = [:]  // keyed by deviceId
    func register(...) -> ClientRecord
    func markOffline(deviceId:)
    func updateHeartbeat(deviceId:)
    func peerID(for deviceId:) -> MCPeerID?
    func allOnlineClients() -> [ClientRecord]
}
deviceId for iOS clients = origin.deviceId from session.hello. If absent, falls back to MCPeerID.displayName.
HeartbeatManager

Tracks lastPingTimes: [String: Date] per deviceId
Timer checks every 15s; if no ping for 60s → fires onDeviceTimedOut callback
SessionManager connects this to mark device offline + broadcast presence.update

SessionManager

Generates sessionId on startSession() (format: "sess_yyyyMMdd_NNN")
handleHello(envelope:, fromPeer:) → registers in ClientRegistry → returns session.welcome envelope
handlePing(envelope:) → updates heartbeat → returns heartbeat.pong envelope
handlePeerDisconnected(peer:) → marks offline → returns presence.update envelope
buildPresenceUpdate() → envelope with all online devices


Step 4: State Stores
Files: StateStores/SceneStateStore.swift, StateStores/DeckStateStore.swift, StateStores/WhiteboardStateStore.swift, StateStores/DeduplicationCache.swift
SceneStateStore
swift@MainActor final class SceneStateStore: ObservableObject {
    @Published private(set) var mode: String = "deck"  // "deck" | "whiteboard"
    @Published private(set) var sceneVersion: Int = 0

    func handleSetMode(envelope: Envelope) -> [Envelope]  // ack + modeChanged broadcast
    func buildFull() -> Envelope
}
Maps to existing HostMode enum in UI: .courseware ↔ "deck", .whiteboard ↔ "whiteboard".
DeckStateStore
swift@MainActor final class DeckStateStore: ObservableObject {
    @Published private(set) var deckVersion: Int = 0
    @Published var deckId: String = "deck_main"
    @Published var fileId: String?
    @Published var fileName: String?
    @Published var ossUrl: String?
    @Published var md5: String?
    @Published var slideIndex: Int = 0
    @Published var slideCount: Int = 0
    @Published var danmakuEnabled: Bool = true

    private let pptMonitor: PowerPointMonitorService
    private let danmakuEngine: DanmakuEngine

    func handleNext/Prev/Goto(envelope:) -> [Envelope]  // ack + deck.delta(slideChanged)
    func handleDanmakuSend(envelope:) -> [Envelope]      // broadcast event, feed DanmakuEngine
    func handleDanmakuToggle/Clear(envelope:) -> [Envelope]
    func handleMetaUpdate(envelope:) -> [Envelope]
    func buildFull() -> Envelope
}
PPT integration: Observes pptMonitor.$state via Combine. When PPT monitor detects host-side slide change (teacher clicking in PowerPoint), updates slideIndex/slideCount and returns deck.delta(slideChanged) for broadcast. When client sends deck.goto, uses AppleScript to navigate PowerPoint.
Danmaku integration: handleDanmakuSend calls danmakuEngine.enqueue(text:sender:) — replaces the current direct onMessageReceived → enqueue wiring.
WhiteboardStateStore
swift@MainActor final class WhiteboardStateStore: ObservableObject {
    @Published private(set) var wbVersion: Int = 0
    @Published var boardId: String = "wb_main"
    @Published var currentPageId: String = "page_1"
    @Published var pages: [WbPage] = [WbPage(pageId: "page_1", elements: [])]
    @Published var activeStrokes: [String: WbStrokeInProgress] = [:]

    // All handle methods return [Envelope] (ack + wb.delta broadcast)
    func handleStrokeBegin/Append/End(envelope:) -> [Envelope]
    func handleTextCreate/Update(envelope:) -> [Envelope]
    func handleNoteCreate/Update(envelope:) -> [Envelope]
    func handleShapeCreate/Update(envelope:) -> [Envelope]
    func handleErase(envelope:) -> [Envelope]     // full-delete mode
    func handleDelete(envelope:) -> [Envelope]
    func handleClear(envelope:) -> [Envelope]
    func handlePageSet(envelope:) -> [Envelope]
    func buildFull() -> Envelope
}
WbElement: Flat struct with optionals (not enum associated values) — simpler Codable:
swiftstruct WbElement: Codable, Identifiable {
    let elementId: String; let type: WbElementType
    var color: String?; var width: Double?; var points: [[Double]]?
    var x: Double?; var y: Double?; var w: Double?; var h: Double?
    var text: String?; var fontSize: Double?; var textColor: String?; var bgColor: String?
    var shapeType: String?; var strokeColor: String?; var fillColor: String?; var strokeWidth: Double?
    // ...
}
Stroke lifecycle: stroke.begin creates entry in activeStrokes. stroke.append (qos=realtime, no ack) adds points. stroke.end commits to pages[current].elements, removes from activeStrokes, increments wbVersion, broadcasts wb.delta(strokeCommitted).
DeduplicationCache
LRU cache of recent msgIds. Max 1000 entries, 5-minute TTL. isDuplicate(_:) checks; record(_:) stores.

Step 5: CommandDispatcher + SyncManager
Files: Services/CommandDispatcher.swift, Services/SyncManager.swift
CommandDispatcher
swift@MainActor final class CommandDispatcher {
    func dispatch(_ envelope: Envelope, fromPeer: MCPeerID) -> [Envelope]
}
Flow:

Validate envelope (v=1, valid kind/domain)
Dedup check on msgId
Route by (domain, action):

(system, session.hello) → sessionManager.handleHello
(system, heartbeat.ping) → sessionManager.handlePing
(system, sync.request) → syncManager.handleSyncRequest
(scene, setMode) → sceneStore.handleSetMode
(deck, next/prev/goto) → deckStore.handleSlideCommand
(deck, danmaku.send) → deckStore.handleDanmakuSend
(wb, stroke.*) → wbStore.handleStroke*
etc.


Record msgId in dedup cache
Return response envelopes

For unrecognized domain/action → return error envelope with UNSUPPORTED_ACTION.
SyncManager
swift@MainActor final class SyncManager {
    func handleSyncRequest(envelope: Envelope) -> [Envelope]
}
Reads payload.domain, calls the corresponding store's buildFull(), returns the full snapshot envelope.

Step 6: OSS Upload
Files: Services/OSSConfig.swift, Services/OSSUploadService.swift
SPM dependency: Add https://github.com/aliyun/alibabacloud-oss-swift-sdk-v2 via Xcode > File > Add Package Dependencies.
OSSConfig
swiftstruct OSSConfig {
    static let region = "cn-shanghai"
    static let endpoint = "https://oss-cn-shanghai.aliyuncs.com"
    static let bucket = "mem-mi-classweave"
    static let accessKeyId = "<REDACTED_ALIYUN_AK>"
    static let accessKeySecret = "<REDACTED_ALIYUN_SK>"
}
OSSUploadService flow

Teacher confirmation prompt: "检测到课件，是否同步给学生查看？"
AppleScript: save active presentation in "..." as save as PDF
Compute MD5 (CommonCrypto/CryptoKit)
HEAD request to check if classweave/{md5}.pdf exists → skip if yes
Upload PDF to OSS
Return UploadResult { ossUrl, md5, fileId }
DeckStateStore updates state → broadcasts deck.full


Step 7: Fullscreen Whiteboard
Files: Views/Whiteboard/WhiteboardPanel.swift, WhiteboardWindowController.swift, WhiteboardCanvasView.swift, WhiteboardToolbar.swift
WhiteboardPanel (NSPanel)
Like OverlayPanel but key differences:

ignoresMouseEvents = false (accepts mouse input)
canBecomeKey = true (can receive keyboard events)
backgroundColor = .white, isOpaque = true
Same window level as OverlayPanel (above fullscreen)

WhiteboardCanvasView (NSView, NOT SwiftUI)
NSView for precise mouse tracking:

mouseDown → generate wb.stroke.begin
mouseDragged → batch points, generate wb.stroke.append every ~50ms
mouseUp → generate wb.stroke.end
draw(_:) renders all committed elements + active strokes
Observes WhiteboardStateStore for element changes → setNeedsDisplay()

Teacher's drawing goes through full protocol flow: canvas → WhiteboardStateStore → broadcast wb.delta.
WhiteboardToolbar (SwiftUI)
Floating toolbar with Chinese labels:

画笔 (Pen), 文本 (Text), 便签 (Note), 形状 (Shape), 橡皮擦 (Eraser), 清除 (Clear), 换页 (Page), 关闭白板 (Close)
"关闭白板" triggers scene.setMode(deck) via SceneStateStore

WhiteboardWindowController

Shows/hides panel when SceneStateStore.mode changes to/from "whiteboard"
Hosts both the canvas NSView and toolbar NSHostingView


Step 8: App Wiring
File: ClassWeaveHostApp.swift
New init dependency graph:
swiftlet registry = ClientRegistry()
let heartbeat = HeartbeatManager(logger: store)
let session = SessionManager(registry: registry, heartbeat: heartbeat, logger: store)
let sceneStore = SceneStateStore(logger: store)
let deckStore = DeckStateStore(pptMonitor: pptMon, danmakuEngine: engine, logger: store)
let wbStore = WhiteboardStateStore(logger: store)
let dedup = DeduplicationCache()
let syncManager = SyncManager(sceneStore: sceneStore, deckStore: deckStore, wbStore: wbStore)
let dispatcher = CommandDispatcher(session: session, sceneStore: sceneStore, deckStore: deckStore, wbStore: wbStore, dedup: dedup, syncManager: syncManager, logger: store)
Wire MPC → dispatcher → MPC response loop:
swifthostMgr.onDataReceived = { [weak dispatcher] data, peer in
    guard let envelope = try? JSONDecoder().decode(Envelope.self, from: data) else { return }
    let responses = dispatcher?.dispatch(envelope, fromPeer: peer) ?? []
    for response in responses {
        // route based on response.target
    }
}
Remove old onMessageReceived wiring (replaced by dispatcher).
File: ViewModels/HostViewModel.swift

Add new dependencies: sessionManager, sceneStore, deckStore, wbStore
mode derives from sceneStore.mode (mapped to HostMode)
devices derives from ClientRegistry.clients instead of raw MPC peer diffing
Forward new store objectWillChange signals
startSession() also calls sessionManager.startSession()
Existing computed properties (slideProgressText, etc.) updated to read from deckStore where appropriate


Implementation Order
StepFilesDepends OnCheckpoint1Protocol/EnvelopeTypes.swift, Protocol/MessageFactory.swiftNothingCompiles standalone. Round-trip JSON encode/decode works.2StateStores/DeduplicationCache.swiftStep 1Compiles.3StateStores/SceneStateStore.swiftStep 1Compiles. handleSetMode returns correct envelopes.4StateStores/DeckStateStore.swiftStep 1Compiles (PPT monitor ref can be nil initially).5StateStores/WhiteboardStateStore.swiftStep 1Compiles. Stroke lifecycle works.6Session/ClientRegistry.swift, Session/HeartbeatManager.swift, Session/SessionManager.swiftStep 1Compiles. Hello/welcome exchange works.7Services/CommandDispatcher.swift, Services/SyncManager.swiftSteps 1-6Full dispatch pipeline compiles.8MPCHostManager.swift changesStep 7Existing build still compiles. New callbacks added.9ClassWeaveHostApp.swift + HostViewModel.swift wiringSteps 1-8Full app compiles and runs. Client can connect and exchange protocol messages.10Services/OSSConfig.swift, Services/OSSUploadService.swiftStep 4PPT export + OSS upload works. deck.full contains valid ossUrl.11Views/Whiteboard/* (4 files)Step 5Whiteboard opens fullscreen, drawing works, elements render.12End-to-end validationAllSee verification section below.

Verification

Session: iOS client sends session.hello → receives session.welcome with sessionId and domain versions
Presence: Connect/disconnect iOS client → presence.update broadcast with correct device list
Heartbeat: Stop sending pings from client → after 60s, host marks offline, broadcasts presence.update
Scene: Client sends scene.setMode(whiteboard) → host switches mode → broadcasts scene.modeChanged → whiteboard opens
Deck navigation: Client sends deck.goto(slideIndex: 5) → PPT navigates → host broadcasts deck.delta(slideChanged)
Deck from PPT: Teacher clicks next slide in PowerPoint → host detects → broadcasts deck.delta(slideChanged)
Danmaku: Client sends deck.danmaku.send → text appears on overlay → event broadcast to all clients
OSS: Open PPT → teacher confirms sync → PDF exported → uploaded to OSS → deck.full broadcast with ossUrl
Whiteboard draw: Teacher draws stroke on whiteboard canvas → wb.delta(strokeCommitted) broadcast
Sync: Client sends sync.request(domain: "deck") → receives deck.full with current state
Dedup: Send same msgId twice → second one ignored, no double-apply
Existing UI: All existing views continue to work — sidebar, device list, danmaku preview, debug events

需要什么修改吗
```

## Prompt 8

```text
请给我一份英文的提示词。
```

## Prompt 9

```text
不需要完整的 针对之前的补充的就行
```

## Prompt 10

```text
BUILD SUCCEEDED. All four whiteboard files are now in place and the full project compiles cleanly.

Step 8 is complete. Here's what was created:

WhiteboardToolbar.swift — SwiftUI floating toolbar with Chinese labels:

Tool buttons: 画笔, 文本, 便签, 形状 (sub-menu: 矩形/椭圆/直线/箭头), 橡皮擦
Color picker + stroke width selector (细/中/粗/特粗)
Actions: 清除, 换页 (上一页/下一页/新建页), 关闭白板
Active tool highlighted with accent color
WhiteboardWindowController.swift — Panel lifecycle manager:

Observes SceneStateStore.mode — shows panel on "whiteboard", hides on "deck"
Creates fullscreen WhiteboardPanel with WhiteboardCanvasView + toolbar overlay
Toolbar actions route through the protocol layer: clear → wbStore.handleClear, page nav → wbStore.handlePageSet, close → sceneStore.setModeFromHost("deck")
Wired into ClassWeaveHostApp.swift init
ClassWeaveHostApp.swift updated to create and retain WhiteboardWindowController

All 8 implementation steps are now complete. The full Phase 1 protocol layer is built:

✅ Protocol envelope types + MessageFactory
✅ MPC data callbacks + targeted send
✅ Session management (hello/welcome, presence, heartbeat)
✅ State stores (Scene, Deck, Whiteboard, Dedup)
✅ CommandDispatcher + SyncManager + OutboundRouter
✅ App wiring (ClassWeaveHostApp + HostViewModel)
✅ OSS upload service (REST API with HMAC-SHA1)
✅ Fullscreen whiteboard (Panel + Canvas + Toolbar + Controller)

但是白板功能没有实现，需要检查一下入口，界面还是待实现：
请给我ClaudeCode提示词让他检查一下
```
