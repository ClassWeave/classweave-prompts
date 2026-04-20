---
title: "ClassWeave Flutter Client — Build Prompt"
date: 2026-03-22
scope: client
phase: 01-scaffold
source: claude-code
prompts: 9
---

# ClassWeave Flutter Client — Build Prompt

> 来源：`claude-code`　·　共 9 条用户提示词。 已按照仓库脱敏规则去除路径 / 凭据 / 邮箱 / 手机号等敏感信息。

## Prompt 1

```text
# ClassWeave Flutter Client — Build Prompt
## Project Context
You are building the Flutter client app for **ClassWeave**, a classroom collaboration system. The macOS Host app (`classweave-host`) is already fully implemented and working. Your task is to build the Flutter client that connects to it.
**Reference documents** (READ THESE FIRST — they are the single source of truth):
- `classweave-docs/protocol.md` — the authoritative wire protocol specification
- `classweave-docs/project_architecture.md` — architecture and development phases
**Reference implementation** (READ to understand the Host-side behavior):
- `classweave-host/ClassWeaveHost/ClassWeaveHost/Protocol/EnvelopeTypes.swift` — Envelope structure, enums, whiteboard element types
- `classweave-host/ClassWeaveHost/ClassWeaveHost/Protocol/MessageFactory.swift` — how Host constructs messages
- `classweave-host/ClassWeaveHost/ClassWeaveHost/Services/CommandDispatcher.swift` — how Host dispatches incoming commands
- `classweave-host/ClassWeaveHost/ClassWeaveHost/Session/SessionManager.swift` — session.hello/welcome handling
- `classweave-host/ClassWeaveHost/ClassWeaveHost/StateStores/DeckStateStore.swift` — deck state management
- `classweave-host/ClassWeaveHost/ClassWeaveHost/StateStores/WhiteboardStateStore.swift` — whiteboard state management
- `classweave-host/ClassWeaveHost/ClassWeaveHost/MPCHostManager.swift` — MPC host-side implementation
If anything in your implementation conflicts with `protocol.md`, follow `protocol.md`.
---
## 1. Project Setup
Create a new Flutter project at `~/project/MEM/classweave/classweave-client`.
```bash
flutter create classweave_client --org report.mem.mi --project-name classweave_client
Then rename/move the generated directory to classweave-client (with hyphen) to match the docs convention.
Minimum SDK Targets
* iOS: 16.0
* Android: minSdk 24 (prepare for later, do NOT implement Android transport yet)
* Flutter: latest stable (3.x)
Dependencies (pubspec.yaml)
dependencies:
flutter:
sdk: flutter
flutter_riverpod: ^2.5.0
riverpod_annotation: ^2.3.0
freezed_annotation: ^2.4.0
json_annotation: ^4.9.0
uuid: ^4.0.0
pdfrx: ^1.0.0         # PDF rendering for deck slides
path_provider: ^2.1.0
http: ^1.2.0           # for downloading PDF from OSS
connectivity_plus: ^6.0.0
collection: ^1.18.0
dev_dependencies:
flutter_test:
sdk: flutter
build_runner: ^2.4.0
freezed: ^2.5.0
json_serializable: ^6.8.0
riverpod_generator: ^2.4.0
Use flutter pub get and then dart run build_runner build after adding models.
2. Architecture Overview
2.1 Core Principle
The client is non-authoritative. It:
* Sends cmd messages to Host
* Receives state.full, state.delta, ack, error, event from Host
* May use optimistic local preview for UX, but MUST overwrite local state when Host's authoritative delta arrives
* Must NEVER invent business versions or emit authoritative ack
2.2 Layered Architecture
┌──────────────────────────────────────────────────────────┐
│  UI Layer  (phone/ tablet/ shared/)                      │
│  Riverpod providers consume state, dispatch user actions │
├──────────────────────────────────────────────────────────┤
│  Feature Layer  (session/ scene/ deck/ whiteboard/)      │
│  Feature-specific providers, state models, logic         │
├──────────────────────────────────────────────────────────┤
│  Core Layer  (protocol/ models/ services/)               │
│  Envelope, MessageFactory, CommandEmitter, StateApplier  │
├──────────────────────────────────────────────────────────┤
│  Transport Layer  (transport/)                           │
│  TransportInterface → MPCTransport / (future) NearbyTransport │
└──────────────────────────────────────────────────────────┘
2.3 Directory Structure
lib/
├── main.dart
├── app/
│   ├── app.dart                    # MaterialApp / root widget
│   ├── router.dart                 # navigation
│   └── theme.dart                  # custom design system
├── core/
│   ├── protocol/
│   │   ├── envelope.dart           # Envelope model (freezed)
│   │   ├── envelope_codec.dart     # JSON encode/decode
│   │   ├── message_factory.dart    # client-side message construction
│   │   ├── domains.dart            # Domain, Kind, Role, TargetType enums
│   │   └── actions.dart            # action string constants
│   ├── models/
│   │   ├── participant.dart
│   │   ├── target.dart
│   │   ├── delivery.dart
│   │   ├── relay.dart
│   │   ├── state_version.dart
│   │   ├── device_info.dart
│   │   ├── deck_state.dart
│   │   ├── whiteboard_state.dart
│   │   ├── wb_element.dart
│   │   ├── wb_page.dart
│   │   └── scene_state.dart
│   └── services/
│       ├── command_emitter.dart     # sends cmd envelopes
│       ├── state_applier.dart       # dispatches incoming envelopes to feature stores
│       ├── heartbeat_service.dart   # 15s ping, 60s timeout detection
│       ├── reconnect_manager.dart   # exponential backoff reconnect
│       └── pdf_cache_service.dart   # download + cache PDF from OSS
├── features/
│   ├── session/
│   │   ├── session_provider.dart    # session state, hello/welcome flow
│   │   └── session_state.dart
│   ├── scene/
│   │   ├── scene_provider.dart      # current mode (deck/whiteboard)
│   │   └── scene_state.dart
│   ├── deck/
│   │   ├── deck_provider.dart       # deck state, slide navigation
│   │   ├── deck_state.dart
│   │   └── danmaku_provider.dart    # danmaku send/receive
│   ├── whiteboard/
│   │   ├── wb_provider.dart         # whiteboard state, element management
│   │   ├── wb_state.dart
│   │   ├── wb_tool_state.dart       # current tool selection
│   │   └── stroke_collector.dart    # three-stage stroke lifecycle
│   └── devices/
│       ├── devices_provider.dart    # presence.update device list
│       └── device_model.dart
├── transport/
│   ├── transport_interface.dart     # abstract TransportAdapter
│   ├── mpc_transport.dart           # iOS MPC via Platform Channel
│   └── nearby_transport.dart        # (stub for Phase 2)
└── ui/
    ├── phone/
    │   ├── phone_shell.dart         # phone layout scaffold
    │   ├── phone_deck_page.dart
    │   ├── phone_whiteboard_page.dart
    │   └── phone_connect_page.dart
    ├── tablet/
    │   ├── tablet_shell.dart        # tablet layout scaffold
    │   ├── tablet_deck_page.dart
    │   ├── tablet_whiteboard_page.dart
    │   └── tablet_connect_page.dart
    └── shared/
        ├── connection_status_bar.dart
        ├── device_list_widget.dart
        ├── deck_viewer.dart         # PDF page display + navigation
        ├── danmaku_overlay.dart     # danmaku floating text
        ├── danmaku_input.dart       # danmaku text input
        ├── whiteboard_canvas.dart   # CustomPaint canvas
        ├── wb_toolbar.dart          # tool selection bar
        ├── username_dialog.dart     # initial username entry
        └── design_tokens.dart       # colors, typography, spacing
3. Protocol Layer (CRITICAL — must match Host exactly)
3.1 Envelope Model
Create a freezed model that exactly matches the wire format. Reference classweave-host/ClassWeaveHost/ClassWeaveHost/Protocol/EnvelopeTypes.swift for the exact structure.
@freezed
class Envelope with _$Envelope {
const factory Envelope({
required int v,              // always 1
required String msgId,
required int ts,             // Unix ms
String? sessionId,
required String kind,        // cmd | state.full | state.delta | ack | error | event
required String domain,      // system | scene | deck | wb
required String action,
Participant? sender,
Participant? origin,
Target? target,
Relay? relay,
Delivery? delivery,
int? seq,
String? ackOf,
StateVersion? state,
Map<String, dynamic>? payload,
  }) = _Envelope;
factory Envelope.fromJson(Map<String, dynamic> json) => _$EnvelopeFromJson(json);
}
3.2 Enums (use string values matching protocol)
// These are string-typed to match JSON wire format
class Kind {
static const cmd = 'cmd';
static const stateFull = 'state.full';
static const stateDelta = 'state.delta';
static const ack = 'ack';
static const error = 'error';
static const event = 'event';
}
class Domain {
static const system = 'system';
static const scene = 'scene';
static const deck = 'deck';
static const wb = 'wb';
}
class Role {
static const host = 'host';
static const ios = 'ios';
static const bridge = 'bridge';
static const android = 'android';
}
3.3 Client-Side MessageFactory
The client constructs ONLY cmd and event messages. It never emits state.full, state.delta, or business ack.
Key messages the client sends:
actiondomainkindwhensession.hellosystemcmdon connectheartbeat.pingsystemeventevery 15ssync.requestsystemcmdon join, reconnect, version mismatchsetModescenecmduser switches modenextdeckcmduser taps next slideprevdeckcmduser taps prev slidegotodeckcmduser jumps to slidedanmaku.senddeckcmduser sends danmakustroke.beginwbcmdpen downstroke.appendwbcmdpen move (realtime qos)stroke.endwbcmdpen up (ack qos)text.createwbcmdcreate texttext.updatewbcmdedit textnote.createwbcmdcreate sticky notenote.updatewbcmdedit noteshape.createwbcmdcreate shapeshape.updatewbcmdedit shapeerase.applywbcmderaser deletes elementselement.deletewbcmddelete elementclearwbcmdclear pagepage.setwbcmdswitch page
For session.hello payload:
{
"deviceName": "<device model name>",
"username": "<user-entered name>",
"role": "ios",
"capabilities": {
"deckControl": true,
"whiteboard": true,
"danmaku": true
},
"appVersion": "1.0.0"
}
IMPORTANT: The role field must be "ios" when running on iPhone/iPad. For future Android, it will be "android".
Each message must include:
* v: 1
* msgId: UUID v4
* ts: current Unix timestamp in milliseconds
* sessionId: current session ID (null before welcome)
* sender and origin: both set to this device's Participant
* target: {"type": "host"} for commands
* relay: {"viaBridge": false, "hop": 0} for direct MPC
* delivery: appropriate qos and sync values
* seq: incrementing per-sender sequence number
3.4 Incoming Message Dispatch (StateApplier)
When receiving an Envelope from Host, dispatch by kind + domain + action:
kind == "event" && domain == "system":
  - action == "session.welcome" → SessionProvider: store sessionId, domain versions, active mode
  - action == "presence.update" → DevicesProvider: update device list
  - action == "heartbeat.pong" → HeartbeatService: record pong received
kind == "state.full":
  - domain == "scene" → SceneProvider: overwrite scene state
  - domain == "deck"  → DeckProvider: overwrite deck state (including ossUrl)
  - domain == "wb"    → WbProvider: overwrite full whiteboard state
kind == "state.delta":
  - domain == "scene" && action == "modeChanged" → SceneProvider: update mode
  - domain == "deck"  → DeckProvider: apply delta (slideChanged, metaUpdated, danmakuToggled, danmakuCleared)
  - domain == "wb"    → WbProvider: apply delta (strokeCommitted, textCreated, textUpdated, noteCreated, noteUpdated, shapeCreated, shapeUpdated, elementErased, elementDeleted, cleared, pageChanged)
kind == "event" && domain == "deck" && action == "danmaku.send":
  → DanmakuProvider: display incoming danmaku
kind == "ack":
  → match by ackOf msgId, resolve pending command futures
kind == "error":
  → handle per error code (see §10 error handling)
4. Transport Layer
4.1 TransportInterface (abstract)
abstract class TransportAdapter {
Stream<TransportState> get stateStream;
Stream<Envelope> get messageStream;
Future<void> startDiscovery();
Future<void> stopDiscovery();
Stream<DiscoveredPeer> get discoveredPeers;
Future<void> connectToPeer(String peerId);
Future<void> disconnect();
Future<void> send(Envelope envelope);
TransportState get currentState;
}
enum TransportState {
  disconnected,
  discovering,
  connecting,
  connected,
}
class DiscoveredPeer {
final String peerId;
final String displayName;
final Map<String, String>? discoveryInfo;
}
4.2 MPC Transport (iOS Platform Channel)
Create a custom platform channel plugin WITHIN the project (not a separate package).
Dart side (lib/transport/mpc_transport.dart):
* Uses MethodChannel('com.classweave.mpc') and EventChannel('com.classweave.mpc/events')
* Methods: startBrowsing, stopBrowsing, invitePeer, disconnect, sendData
* Events stream: delivers peer state changes and received data
iOS native side (ios/Runner/MPCClientPlugin.swift):
* Implements FlutterPlugin, FlutterStreamHandler
* Uses MCNearbyServiceBrowser to discover hosts (service type: "cw-poc")
* Uses MCSession with encryptionPreference: .required
* On session(_:didReceive:fromPeer:): decode Data, send through EventChannel
* On browser(_:foundPeer:withDiscoveryInfo:): notify Dart of discovered peers
* On session(_:peer:didChange:): notify Dart of connection state changes
CRITICAL iOS Configuration (ios/Runner/Info.plist):
<key>NSBonjourServices</key>
<array>
<string>_cw-poc._tcp</string>
<string>_cw-poc._udp</string>
</array>
<key>NSLocalNetworkUsageDescription</key>
<string>ClassWeave needs local network access to connect to the classroom host.</string>
The MPC service type is "cw-poc" — this MUST match the Host's advertised service type.
4.3 Nearby Transport (Phase 2 — Stub Only)
Create nearby_transport.dart as a stub that throws UnimplementedError. This ensures the transport abstraction is in place for future Android support via Nearby Connections.
5. Session Flow
5.1 Connection Sequence
1. User opens app → sees username entry dialog (first launch) or connection screen
2. App calls transport.startDiscovery() to browse for Host
3. User taps discovered Host peer → transport.connectToPeer(peerId)
4. On TransportState.connected:
   * Immediately send session.hello with username, deviceId, role, capabilities
   * Transition to "waiting for welcome" state
5. Receive session.welcome:
   * Store sessionId, domain versions (sceneVersion, deckVersion, wbVersion), activeMode
   * Send sync.request for each domain (scene, deck, wb)
   * Start HeartbeatService (15s ping interval)
6. Receive state.full for each domain → populate local state stores
7. Transition to "active" state → show deck or whiteboard based on activeMode
5.2 Client State Machine
disconnected → discovering → connecting → helloSent → waitingWelcome → syncing → active → reconnecting → (back to helloSent)
5.3 DeviceId
Generate a stable deviceId once and persist it (e.g. SharedPreferences). Format: "ios_<uuid>".
5.4 Username
On first launch, show a dialog asking for username. Persist in SharedPreferences. Allow changing in settings.
6. Heartbeat & Reconnect
6.1 HeartbeatService
* Send heartbeat.ping every 15 seconds after session is active
* Track last heartbeat.pong received timestamp
* If no pong for 60 seconds, consider connection lost → trigger reconnect
6.2 ReconnectManager
When disconnection is detected (transport state change OR heartbeat timeout):
1. Stop heartbeat
2. Transition to reconnecting state
3. Attempt transport reconnect with exponential backoff: 2s → 4s → 8s → 16s → 30s (capped)
4. On successful transport reconnect:
   * Send session.hello again (same username + deviceId)
   * Receive session.welcome with fresh domain versions
   * Compare with local versions → send sync.request per domain
   * Overwrite ALL local state with authoritative snapshots
   * Resume heartbeat
5. All local operations accumulated during disconnection are DISCARDED — never cached or replayed
7. Deck Feature
7.1 DeckState Model
@freezed
class DeckState with _$DeckState {
const factory DeckState({
String? deckId,
String? fileId,
String? fileName,
String? sourceType,
String? ossUrl,
String? md5,
@Default(0) int slideIndex,
@Default(0) int slideCount,
@Default(true) bool danmakuEnabled,
  }) = _DeckState;
}
7.2 PDF Download & Caching
When deck.full or deck.delta with metaUpdated arrives with a new ossUrl:
1. Check local cache by md5 hash
2. If cached, use local file
3. If not, download PDF from ossUrl using http package
4. Save to app documents directory: classweave_pdfs/<md5>.pdf
5. Render with pdfrx
7.3 Slide Navigation
* Display current slide based on slideIndex (0-based)
* User can swipe or tap navigation buttons to send deck.next, deck.prev, deck.goto
* When deck.delta with action: "slideChanged" arrives, update slideIndex to the authoritative value
* Client preview may show optimistic page turn, but MUST snap to Host's authoritative slideIndex on delta
7.4 Danmaku
Sending: User types text → send deck.danmaku.send cmd with payload {"text": "..."}.
Receiving: When kind: "event", domain: "deck", action: "danmaku.send" arrives, display floating text overlay:
* Danmaku text floats from right to left across the screen
* Use a lightweight overlay (e.g. Overlay or Stack with animated Positioned)
* Multiple danmaku can be on screen simultaneously in different "lanes"
* Each danmaku has a configurable duration (e.g. 5 seconds to traverse screen)
8. Whiteboard Feature
8.1 WhiteboardState Model
@freezed
class WhiteboardState with _$WhiteboardState {
const factory WhiteboardState({
@Default('wb_main') String boardId,
@Default('page_1') String currentPageId,
@Default([]) List<WbPage> pages,
  }) = _WhiteboardState;
}
@freezed
class WbPage with _$WbPage {
const factory WbPage({
required String pageId,
@Default([]) List<WbElement> elements,
  }) = _WbPage;
}
8.2 Element Types
@freezed
class WbElement with _$WbElement {
const factory WbElement.stroke({
required String elementId,
required String color,
required double width,
required List<List<double>> points,
  }) = WbStroke;
const factory WbElement.text({
required String elementId,
required double x,
required double y,
required double w,
required double h,
required String text,
@Default(28) double fontSize,
@Default('#111111') String color,
@Default('left') String align,
  }) = WbText;
const factory WbElement.note({
required String elementId,
required double x,
required double y,
required double w,
required double h,
required String text,
@Default('#FFE66D') String bgColor,
@Default('#333333') String textColor,
  }) = WbNote;
const factory WbElement.shape({
required String elementId,
required String shapeType, // rect | ellipse | line | arrow
required double x,
required double y,
required double w,  // may be negative for line/arrow
required double h,  // may be negative for line/arrow
@Default('#007AFF') String strokeColor,
@Default('transparent') String fillColor,
@Default(3.0) double strokeWidth,
  }) = WbShape;
}
8.3 Whiteboard Canvas (CustomPaint)
Use Flutter CustomPaint with a CustomPainter that renders all elements on the current page:
* Strokes: draw Path through points with specified color and width
* Text: use TextPainter at (x, y) with width constraint
* Notes: draw rounded rectangle with bgColor, then text inside
* Shapes:
   * rect: canvas.drawRect from (x,y) to (x+w, y+h)
   * ellipse: canvas.drawOval inscribed in rect
   * line: canvas.drawLine from (x,y) to (x+w, y+h)
   * arrow: draw line + arrowhead at end point (x+w, y+h)
   * NOTE: for line/arrow, w and h may be negative — use (x,y) as start, (x+w, y+h) as end, do NOT normalize to bounding box
8.4 Stroke Three-Stage Lifecycle
When user draws with pen/brush tool:
1. Pen down → generate temporary elementId (e.g. stroke_tmp_<uuid>)
   * Send wb.stroke.begin with {boardId, pageId, elementId, color, width, points: [[x,y]]}
   * QoS: ack
   * Show local preview immediately
2. Pen move → accumulate points, batch-send periodically (e.g. every 50ms or 5 points)
   * Send wb.stroke.append with accumulated new points
   * QoS: realtime (may be lossy, that's OK)
   * Update local preview
3. Pen up → send final
   * Send wb.stroke.end with all remaining points
   * QoS: ack
   * Wait for Host's wb.delta with action: "strokeCommitted" → overwrite local preview with authoritative element
For strokes from OTHER users (received via wb.delta), render directly from the committed element data.
For in-progress strokes from other users (received via realtime stroke.begin/stroke.append): maintain a separate Map<String, WbStrokeInProgress> and render them as "ghost" strokes. On strokeCommitted delta, remove from in-progress and add to committed elements.
8.5 Eraser
Eraser v1 is full-element delete only — no path cutting.
Implementation:
* When eraser tool is active and user touches/drags on canvas
* Hit-test against elements on current page
* For touched elements, send wb.erase.apply with {boardId, pageId, mode: "full-delete", targetElementIds: [...]}
* Show optimistic local delete, but restore if Host sends error
8.6 Tool State
enum WbTool { pen, text, note, shape, eraser, select }
enum ShapeType { rect, ellipse, line, arrow }
@riverpod
class WbToolState extends _$WbToolState {
// current tool, color, stroke width, shape type, etc.
}
9. Scene Management
9.1 SceneState
@freezed
class SceneState with _$SceneState {
const factory SceneState({
@Default('deck') String mode, // 'deck' | 'whiteboard'
@Default(0) int sceneVersion,
  }) = _SceneState;
}
9.2 Mode Switching
* When scene.modeChanged delta arrives, update mode and switch UI accordingly
* Client may send scene.setMode cmd to request mode change (if permission allows)
* On mode change: immediately transition UI to show deck view or whiteboard view
10. Error Handling
Implement the following client-side error response strategy:
Error CodeClient BehaviorVERSION_MISMATCHAutomatically send sync.request to recover stateINVALID_PAYLOADLog error, discard the operation, do NOT retryUNSUPPORTED_ACTIONLog error, discard the operation, do NOT retryHOST_BUSYExponential backoff retry, max 3 attemptsPERMISSION_DENIEDShow UI snackbar/notification to user, do NOT retry

## 11. UI Design System
Use a **custom design system** inspired by the reference images provided. The overall aesthetic is: warm, modern, education-focused, with playful but professional polish. Think "premium education app" — NOT generic Material/Cupertino.
### Reference Images (saved in workspace)
Study these before designing any screen:
- `~/.cursor/projects/Users-evyn-project-MEM-classweave/assets/image-39207e8b-800e-437f-9809-46cbc0158a38.png` — Sign-in style: dark hero area + white card bottom
- `~/.cursor/projects/Users-evyn-project-MEM-classweave/assets/image-967c10a5-0e2c-4228-933d-fd38d37ed191.png` — Peer list: large rounded cards, warm accents
- `~/.cursor/projects/Users-evyn-project-MEM-classweave/assets/image-5c0879a4-de9c-436b-a748-e871d2f87747.png` — iPad layout: multi-panel split, tab navigation
- `~/.cursor/projects/Users-evyn-project-MEM-classweave/assets/image-363f4599-ea52-46c8-9100-9735b5694b74.png` — Components: cards, charts, homework, transcription
### 11.1 Design Tokens
Create `design_tokens.dart`:
**Color Palette** (soft lavender / warm neutral theme inspired by references):
```dart
class AppColors {
// Primary - soft lavender/purple (from reference iPad design)
static const primary = Color(0xFF7C5CFC);       // main accent purple
static const primaryLight = Color(0xFFBBADFF);   // lighter purple
static const primaryBg = Color(0xFFF0EDFF);      // very light purple background
// Surface & Background
static const surface = Color(0xFFFAFAF9);        // warm white
static const surfaceCard = Color(0xFFFFFFFF);     // card white
static const background = Color(0xFFF5F3EF);     // warm light gray
static const backgroundDark = Color(0xFF1A1A2E); // dark hero areas
// Text
static const textPrimary = Color(0xFF1A1A2E);    // near black
static const textSecondary = Color(0xFF6B7280);  // gray
static const textOnDark = Color(0xFFFFFFFF);
// Accents
static const amber = Color(0xFFF59E0B);          // yellow tags
static const pink = Color(0xFFF472B6);           // pink accents
static const mint = Color(0xFF6EE7B7);           // green accents / online status
static const coral = Color(0xFFFB7185);          // danmaku / alerts
// Semantic
static const success = Color(0xFF10B981);
static const error = Color(0xFFEF4444);
static const warning = Color(0xFFF59E0B);
// Connection status
static const connected = Color(0xFF10B981);
static const connecting = Color(0xFFF59E0B);
static const disconnected = Color(0xFFEF4444);
}
Typography (clean, readable, slightly rounded feel):
class AppTypography {
// Use system fonts with weight variations
// Consider: Google Fonts 'Nunito' or 'Plus Jakarta Sans' for display
static const displayLarge = TextStyle(fontSize: 28, fontWeight: FontWeight.w800, height: 1.2);
static const displayMedium = TextStyle(fontSize: 24, fontWeight: FontWeight.w700, height: 1.3);
static const titleLarge = TextStyle(fontSize: 20, fontWeight: FontWeight.w700, height: 1.3);
static const titleMedium = TextStyle(fontSize: 18, fontWeight: FontWeight.w600, height: 1.4);
static const bodyLarge = TextStyle(fontSize: 16, fontWeight: FontWeight.w400, height: 1.5);
static const bodyMedium = TextStyle(fontSize: 14, fontWeight: FontWeight.w400, height: 1.5);
static const caption = TextStyle(fontSize: 12, fontWeight: FontWeight.w500, height: 1.4);
static const label = TextStyle(fontSize: 13, fontWeight: FontWeight.w600, height: 1.3, letterSpacing: 0.3);
}
Dimensions:
class AppDimens {
static const radiusSmall = 8.0;
static const radiusMedium = 12.0;
static const radiusLarge = 16.0;
static const radiusXL = 20.0;
static const radiusCard = 24.0;     // large rounded cards like references
static const radiusFull = 999.0;    // pill shape
static const spacingXS = 4.0;
static const spacingSM = 8.0;
static const spacingMD = 12.0;
static const spacingLG = 16.0;
static const spacingXL = 24.0;
static const spacingXXL = 32.0;
static const spacing3XL = 48.0;
static const cardElevation = BoxShadow(
    color: Color(0x14000000),  // very subtle
    blurRadius: 12,
    offset: Offset(0, 4),
  );
static const cardElevationHover = BoxShadow(
    color: Color(0x1F000000),
    blurRadius: 20,
    offset: Offset(0, 8),
  );
}
11.2 Pairing / Connection Screen (CRITICAL — user's priority)
This is the first screen users see after entering their name. It features the app logo in the center with a radar scanning animation.
Layout:
┌─────────────────────────────────┐
│                                 │
│   Dark gradient background      │
│   (like reference sign-in)      │
│                                 │
│         ┌─────────┐             │
│         │  LOGO   │             │  ← App logo centered
│         └─────────┘             │
│                                 │
│    ╭ ─ ─ ─ ─ ─ ─ ─ ─ ╮        │  ← Radar rings animation
│    │  ╭ ─ ─ ─ ─ ─ ╮  │        │     (concentric circles pulsing out)
│    │  │  ╭ ─ ─ ╮  │  │        │
│    │  │  │ LOGO │  │  │        │
│    │  │  ╰ ─ ─ ╯  │  │        │
│    │  ╰ ─ ─ ─ ─ ─ ╯  │        │
│    ╰ ─ ─ ─ ─ ─ ─ ─ ─ ╯        │
│                                 │
│      "正在搜索课堂..."           │  ← Searching text with dots animation
│                                 │
│  ┌──────────────────────────┐   │  ← White card slides up when host found
│  │  🟢 Host Name            │   │
│  │     "张老师的课堂"        │   │
│  │              [ 加入 ]    │   │
│  └──────────────────────────┘   │
│                                 │
│  (more hosts appear as cards)   │
└─────────────────────────────────┘
Radar Animation Requirements:
* 3 concentric circles expanding outward from the logo center
* Circles are thin, semi-transparent rings in primaryLight color
* Each ring fades out as it expands (opacity 0.6 → 0.0)
* Staggered timing: rings launch every ~1.2 seconds
* Use AnimationController + CurvedAnimation with Curves.easeOut
* The logo sits at the center, slightly elevated with a soft glow/shadow
* While searching: rings animate continuously
* When host found: rings pause, found host card animates in from bottom
* Use CustomPaint for the rings, NOT just scaled Container widgets, for smooth rendering
Logo placeholder: Since no logo asset exists yet, create a styled placeholder:
// Placeholder logo: rounded square with "CW" text and gradient
Container(
  width: 80, height: 80,
  decoration: BoxDecoration(
    gradient: LinearGradient(colors: [AppColors.primary, AppColors.primaryLight]),
    borderRadius: BorderRadius.circular(20),
    boxShadow: [BoxShadow(color: AppColors.primary.withOpacity(0.3), blurRadius: 20, offset: Offset(0, 8))],
  ),
  child: Center(child: Text('CW', style: TextStyle(color: Colors.white, fontSize: 28, fontWeight: FontWeight.w800))),
)
The logo will be replaced later with an actual asset. Provide an easy-to-find constant for swapping:
// In design_tokens.dart or a dedicated file
class AppAssets {
static const logoPlaceholder = 'assets/images/logo.png'; // replace when available
static const double logoSize = 80;
}
Background: Dark gradient similar to the sign-in reference image:
decoration: BoxDecoration(
  gradient: LinearGradient(
    begin: Alignment.topLeft,
    end: Alignment.bottomRight,
    colors: [Color(0xFF1A1A2E), Color(0xFF16213E), Color(0xFF0F3460)],
  ),
)
Add small decorative floating circles/dots (like the reference sign-in screen) using a few positioned, blurred circles in pastel colors (pink, mint, amber) that drift slowly.
11.3 Username Entry Screen
Before the pairing screen, show a minimal screen to collect the user's display name:
* Clean white background
* App logo at top
* "欢迎加入 ClassWeave" heading
* Single text input field for name with rounded border
* "开始" button (pill-shaped, primary gradient)
* This only shows on first launch; afterwards go directly to pairing screen
11.4 Phone Layout (iPhone)
Single-column layout with smooth transitions. Inspired by reference image 2 (peer list cards).
Active Session — Deck Mode:
┌─────────────────────────────┐
│ ┌─── Status Pill ─────────┐ │  ← Floating pill: "🟢 张老师的课堂 · 12人在线"
│ └─────────────────────────┘ │
│                             │
│ ┌─────────────────────────┐ │
│ │                         │ │
│ │    PDF Slide View       │ │  ← Large, takes most of screen
│ │    (current page)       │ │
│ │                         │ │
│ │   [ < ]  5/32  [ > ]   │ │  ← Slide nav overlaid at bottom of PDF
│ └─────────────────────────┘ │
│                             │
│  ╔═══════════════════════╗  │  ← Danmaku overlay floats above PDF
│  ║  弹幕飘过...           ║  │
│  ╚═══════════════════════╝  │
│                             │
│ ┌─────────────────────────┐ │
│ │ 💬 输入弹幕...    [发送] │ │  ← Bottom input bar, rounded
│ └─────────────────────────┘ │
└─────────────────────────────┘
Active Session — Whiteboard Mode:
┌─────────────────────────────┐
│ ┌─── Status Pill ─────────┐ │
│ └─────────────────────────┘ │
│                             │
│ ┌─────────────────────────┐ │
│ │                         │ │
│ │   Whiteboard Canvas     │ │  ← Full-width canvas, touch to draw
│ │                         │ │
│ │                         │ │
│ │                         │ │
│ └─────────────────────────┘ │
│                             │
│ ┌─────────────────────────┐ │  ← Floating toolbar, rounded pill shape
│ │ 🖊 T 📝 ⬛ 🧹 │ 🎨 ━━ │ │     tools + color picker + stroke width
│ └─────────────────────────┘ │
└─────────────────────────────┘
11.5 Tablet Layout (iPad)
Multi-panel split layout inspired by reference image 3 (iPad classroom app). Use Row with flexible panels.
Active Session — Deck Mode:
┌────────────────────────────────────────────────────────────────────┐
│  ┌─── Status Bar ───────────────────────────────┐  ┌─ Mode ─┐    │
│  │ 🟢 张老师的课堂 · 课件模式 · 12人在线         │  │课件│白板│    │
│  └──────────────────────────────────────────────┘  └────────┘    │
├──────────────┬─────────────────────────────────────────────────────┤
│              │                                                     │
│   Sidebar    │              PDF Slide View                         │
│              │              (large, centered)                      │
│  ┌────────┐  │                                                     │
│  │Devices │  │         [ <  ]   5 / 32   [ >  ]                   │
│  │ 张三 🟢│  │                                                     │
│  │ 李四 🟢│  │  ╔══════════════════════════════════════╗           │
│  │ 王五 🟡│  │  ║     弹幕飘过...                       ║           │
│  └────────┘  │  ╚══════════════════════════════════════╝           │
│              │                                                     │
│  ┌────────┐  ├─────────────────────────────────────────────��───────┤
│  │ Info   │  │  💬 输入弹幕...                           [发送]    │
│  │ 课件名 │  │                                                     │
│  └────────┘  │                                                     │
└──────────────┴─────────────────────────────────────────────────────┘
Active Session — Whiteboard Mode:
┌────────────────────────────────────────────────────────────────────┐
│  Status Bar + Mode Tabs                                            │
├──────────────┬─────────────────────────────────────────────────────┤
│              │                                                     │
│   Sidebar    │          Whiteboard Canvas                          │
│   (same as   │          (large drawing area)                       │
│    above)    │                                                     │
│              │                                                     │
│              │  ┌──────────────────────────────────────────────┐   │
│              │  │ 🖊  T  📝  ⬛  🧹  │  🎨  ━━━  │  ↩️  🗑  │   │
│              │  └──────────────────────────────────────────────┘   │
└──────────────┴─────────────────────────────────────────────────────┘
11.6 Adaptive Layout Detection
enum DeviceLayout { phone, tablet }
DeviceLayout getDeviceLayout(BuildContext context) {
final shortestSide = MediaQuery.of(context).size.shortestSide;
return shortestSide >= 600 ? DeviceLayout.tablet : DeviceLayout.phone;
}
Use this at the shell level to swap between PhoneShell and TabletShell widgets.
11.7 Component Styling Guidelines
Following the reference image aesthetic:
Cards: Large border radius (20-24px), very subtle shadow, white background, generous internal padding (16-20px).
Buttons:
* Primary: gradient (primary → primaryLight), pill-shaped (radiusFull), medium padding
* Secondary: white background with primary border, pill-shaped
* Icon buttons: circular, light background on tap
Status indicators: Small colored dots (8px) — green for connected, amber for connecting, red for disconnected. Use soft glow effect.


Input fields: Rounded (12px radius), light gray background (#F3F4F6), no visible border until focused, focused border in primary color.
Toolbar (whiteboard): Floating pill-shaped container with frosted glass effect (BackdropFilter + semi-transparent white), containing icon buttons with active state highlight.
Danmaku overlay: Semi-transparent text with slight shadow, animates right-to-left. White text with dark shadow for readability over any background.
Transitions: Use Hero animations for logo between screens. Slide-up for discovered host cards. Fade+scale for mode switching.
11.8 Empty States & Loading
* Searching for host: Radar animation (described above)
* No PDF loaded: Illustration placeholder + "等待老师分享课件"
* Whiteboard empty: Light grid pattern background + "在画布上开始创作"
* Reconnecting: Pulsing connection icon + "正在重连..." with attempt counter
11.9 Dark Areas
Following the reference sign-in screen, use dark backgrounds (backgroundDark) for:
* Pairing/connection screen (full dark with radar)
* Username entry hero area (optional)
All other screens use the warm light theme (surface / background).


12. Key Implementation Sequences
12.1 Build Order (follow this sequence)
Phase A: Foundation
1. Protocol models (Envelope, all sub-models) with freezed + json_serializable
2. Enums and action constants
3. Transport interface abstraction
4. MPC Platform Channel plugin (iOS native + Dart binding)
Phase B: Session 5. MessageFactory (client-side) 6. Session flow (hello → welcome → sync) 7. Heartbeat service 8. Reconnect manager 9. Connection UI (discover → connect → username entry)
Phase C: Deck 10. Deck state provider 11. PDF download & cache service 12. Deck viewer UI (PDF rendering with pdfrx) 13. Slide navigation (next/prev/goto) 14. Danmaku send + receive + overlay display
Phase D: Whiteboard 15. Whiteboard state provider 16. Canvas rendering (CustomPaint for all element types) 17. Stroke lifecycle (begin/append/end with local preview) 18. Text, note, shape creation tools 19. Eraser (full-delete mode) 20. Toolbar UI
Phase E: Polish 21. Scene mode switching 22. Phone vs tablet adaptive layout 23. Error handling per error code 24. Edge cases: reconnect during whiteboard drawing, version mismatch recovery
12.2 Testing Each Phase
After each phase, test against the running Host (classweave-host):
* Phase A: verify MPC discovery and raw data exchange
* Phase B: verify session.hello → welcome → sync.request → state.full flow
* Phase C: verify PDF loads, slides sync with Host PPT navigation, danmaku round-trips
* Phase D: verify strokes appear on both Host and client, elements sync correctly
* Phase E: verify mode switching, reconnect recovery, error handling
13. Android Preparation (Do NOT implement, only prepare)
To lay groundwork for future Android support:
1. Transport abstraction is already in place — TransportAdapter interface with MPCTransport implementation. Android will add NearbyTransport.
2. Role detection: Use Platform.isIOS / Platform.isAndroid to set the correct role field in Participant:
String get deviceRole => Platform.isIOS ? 'ios' : 'android';
3. Stub file: Create nearby_transport.dart with class skeleton and throw UnimplementedError().
4. Transport provider: Use a Riverpod provider that returns the appropriate transport based on platform:
@riverpod
TransportAdapter transport(TransportRef ref) {
if (Platform.isIOS) return MPCTransport();
if (Platform.isAndroid) return NearbyTransport(); // Phase 2
throw UnsupportedError('Unsupported platform');
}
5. Do NOT add Android Nearby Connections dependencies or native code yet.
6. Ensure all business logic (session, deck, whiteboard, heartbeat, reconnect) lives in the shared Dart layer, not in platform-specific code.
14. Critical Constraints
1. Protocol fidelity: Wire format MUST exactly match what Host expects. Test by examining Host's CommandDispatcher.swift to see how it parses each action.
2. JSON encoding: Use jsonEncode/jsonDecode with the Envelope model. Ensure null fields are omitted (not sent as null in JSON) to match Host's optional field handling.
3. MPC data format: Data exchanged over MPC is raw Data (bytes). Encode Envelope as UTF-8 JSON string → Uint8List. Decode received Uint8List → UTF-8 string → jsonDecode → Envelope.fromJson.
4. Thread safety: MPC callbacks come on platform threads. Use MethodChannel properly and ensure state updates happen on the main isolate.
5. Deduplication: Track received msgId values to prevent processing duplicates. Keep a bounded cache (e.g. last 200 message IDs).
6. Version tracking: After applying any state.full or state.delta, update local domain version to match state.domainVersion. If a received delta's baseVersion doesn't match local version, send sync.request.
7. Sequence numbers: Maintain a per-device incrementing seq counter for outgoing messages.
15. Files to Read Before Starting
Before writing any code, READ these files from the Host to understand exact message formats:
1. ../classweave-host/ClassWeaveHost/ClassWeaveHost/Protocol/EnvelopeTypes.swift — all type definitions
2. ../classweave-host/ClassWeaveHost/ClassWeaveHost/Protocol/MessageFactory.swift — how Host constructs responses
3. ../classweave-host/ClassWeaveHost/ClassWeaveHost/Services/CommandDispatcher.swift — how Host parses commands
4. ../classweave-host/ClassWeaveHost/ClassWeaveHost/Session/SessionManager.swift — session handling
5. ../classweave-host/ClassWeaveHost/ClassWeaveHost/StateStores/DeckStateStore.swift — deck state
6. ../classweave-host/ClassWeaveHost/ClassWeaveHost/StateStores/WhiteboardStateStore.swift — whiteboard state
7. ../classweave-host/ClassWeaveHost/ClassWeaveHost/MPCHostManager.swift — MPC host side
8. ../classweave-docs/protocol.md — THE source of truth
9. ../classweave-docs/project_architecture.md — architecture context
```

## Prompt 2

```text
Click start no response.
```

## Prompt 3

```text
On the host received:
[20:21:17.819] [macOS/host] Session connecting peer=iPhone state=connecting
[20:21:18.074] [macOS/host] Session connected peer=iPhone state=connected
[20:21:20.668] [macOS/host] Invitation received peer=iPhone
[20:21:20.668] [macOS/host] Invitation accepted peer=iPhone

But on the iPhone screen, still connecting...
```

## Prompt 4

```text
Still stuck in connecting ...
```

## Prompt 5

```text
phase: helloSent | transport: connected
so is this host issue?
```

## Prompt 6

```text
flutter: [MPC-Dart] connectToPeer: Mac Studio
flutter: [MPC-Dart] State transition: TransportState.connected -> TransportState.connecting
flutter: [MPC-Dart] Starting connection state polling
flutter: [Session] Transport state: TransportState.connecting (phase: SessionPhase.connecting)
[CW-MPC] MethodChannel call: invitePeer
[CW-MPC] Inviting peer 'Mac Studio' (displayName: Mac Studio)
[CW-MPC] MethodChannel call: getState
[CW-MPC] getState: ["connectedPeerCount": 1, "hasBrowser": true, "hasSession": true, "connectedPeerNames": ["Mac Studio"], "hasEventSink": true, "discoveredPeerCount": 1]
flutter: [MPC-Dart] Poll: connectedPeers=1, currentState=TransportState.connecting
flutter: [MPC-Dart] Poll detected connection! Forcing connected state.
flutter: [MPC-Dart] State transition: TransportState.connecting -> TransportState.connected
flutter: [Session] Transport state: TransportState.connected (phase: SessionPhase.connecting)
[CW-MPC] MethodChannel call: sendData
Still stuck
```

## Prompt 7

```text
[CW-MPC] Plugin registered
flutter: The Dart VM service is listening on http://127.0.0.1:60252/ka9EMFu15PM=/
flutter: [MPC-Dart] EventChannel listener attached
[CW-MPC] EventChannel onListen — sink ready
flutter: [MPC-Dart] startDiscovery
flutter: [Session] Transport state: TransportState.discovering (phase: SessionPhase.disconnected, wantConnect: false)
[CW-MPC] MethodChannel call: startBrowsing
[CW-MPC] startBrowsing as 'iPhone'
[CW-MPC] Found peer: Mac Studio
flutter: [MPC-Dart] Peer found: Mac Studio
flutter: [MPC-Dart] connectToPeer: Mac Studio (current: TransportState.discovering)
flutter: [MPC-Dart] State transition: TransportState.discovering -> TransportState.connecting
flutter: [MPC-Dart] Starting connection state polling
flutter: [Session] Transport state: TransportState.connecting (phase: SessionPhase.connecting, wantConnect: true)
[CW-MPC] MethodChannel call: invitePeer
[CW-MPC] Inviting peer 'Mac Studio' (displayName: Mac Studio)
[CW-MPC] Session state changed: peer=Mac Studio state=connecting
flutter: [MPC-Dart] State changed: state=connecting peer=Mac Studio
[CW-MPC] Session state changed: peer=Mac Studio state=connected
flutter: [MPC-Dart] State changed: state=connected peer=Mac Studio
flutter: [MPC-Dart] State transition: TransportState.connecting -> TransportState.connected
flutter: [Session] Transport state: TransportState.connected (phase: SessionPhase.connecting, wantConnect: true)
Something is terribly wrong; no clist for remoteID [1639934838] channelID [-1].
[CW-MPC] MethodChannel call: sendData
[CW-MPC] sendData: 618 bytes to ["Mac Studio"]
[CW-MPC] sendData success
Not in connected state, so giving up for participant [61BF6B76] on channel [0].
Not in connected state, so giving up for participant [61BF6B76] on channel [1].
Not in connected state, so giving up for participant [61BF6B76] on channel [2].
Not in connected state, so giving up for participant [61BF6B76] on channel [3].
Not in connected state, so giving up for participant [61BF6B76] on channel [5].
Not in connected state, so giving up for participant [61BF6B76] on channel [8].
flutter: [Session] Transport already connected, sending hello directly
[CW-MPC] MethodChannel call: sendData
[CW-MPC] sendData: 618 bytes to ["Mac Studio"]
[CW-MPC] sendData success

Sent success, but cant receive the message from host.
```

## Prompt 8

```text
[CW-MPC] Session state changed: peer=Mac Studio state=connected
flutter: [MPC-Dart] State changed: state=connected peer=Mac Studio
flutter: [MPC-Dart] State transition: TransportState.connecting -> TransportState.connected
flutter: [Session] Transport state: TransportState.connected (phase: SessionPhase.connecting, wantConnect: true)
[CW-MPC] MethodChannel call: sendData
[CW-MPC] sendData: 618 bytes to ["Mac Studio"]
[CW-MPC] sendData success
error in connection_block_invoke_2: Connection invalid
```

## Prompt 9

```text
flutter: [Session] No welcome after attempt 3, retrying...
flutter: [Session] All hello attempts failed
flutter: [Session] No welcome after attempt 3, retrying...
flutter: [Session] All hello attempts failed
```
