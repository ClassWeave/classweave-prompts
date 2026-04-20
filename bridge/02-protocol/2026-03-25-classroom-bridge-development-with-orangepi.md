---
title: "classroom bridge development with orangepi"
date: 2026-03-25
scope: bridge
phase: 02-protocol
source: specstory
prompts: 38
---

# classroom bridge development with orangepi

> 来源：`specstory`　·　共 38 条用户提示词。 已按照仓库脱敏规则去除路径 / 凭据 / 邮箱 / 手机号等敏感信息。

## Prompt 1

```text
开始开发classroom bridge，使用OrangePI 5B usb3.0到笔记本typec 口进行通讯安装的是安卓12，写一个Claude Code 提示词
```

## Prompt 2

```text
Classroom Bridge Claude Code 提示词编写计划

Implement the plan as specified, it is attached for your reference. Do NOT edit the plan file itself.

To-do's from the plan have already been created. Do not create them again. Mark them as in_progress as you work, starting with the first one. Don't stop until you have completed all the to-dos.
```

## Prompt 3

```text
Implement the plan as specified, it is attached for your reference. Do NOT edit the plan file itself.

To-do's from the plan have already been created. Do not create them again. Mark them as in_progress as you work, starting with the first one. Don't stop until you have completed all the to-dos.
```

## Prompt 4

```text
@classweave-bridge 检查是否符合，并且去除Wifi Aware
```

## Prompt 5

```text
清除 Wi-Fi Aware 并更新 CLAUDE.md

Implement the plan as specified, it is attached for your reference. Do NOT edit the plan file itself.

To-do's from the plan have already been created. Do not create them again. Mark them as in_progress as you work, starting with the first one. Don't stop until you have completed all the to-dos.
```

## Prompt 6

```text
增加检查 Nearby Connection 是否支持的@classweave-bridge 调用
```

## Prompt 7

```text
已经同意权限，WiFi还是OFF
```

## Prompt 8

```text
我在Host启动了但是吴法宪是Bridge状态，一直是未知，请优化
```

## Prompt 9

```text
如何运行Android
```

## Prompt 10

```text
不是 client flutter的
```

## Prompt 11

```text
Mi 10 (mobile)      • adf59de1         • android-arm64  • Android 13 (API 33) 运行这个
```

## Prompt 12

```text
@~/.cursor/projects/Users-evyn-project-MEM-classweave/terminals/1.txt:173-191
```

## Prompt 13

```text
已经运行了，但是无法搜索到Bridge一直显示搜索中。增加调试日志，关于Nearby Connections的
```

## Prompt 14

```text
--------- beginning of crash
--------- beginning of system
--------- beginning of main
2026-03-26 16:53:07.855 20512-20512 Zygote                  report.mem.mi.classweave_client      E  process_name_ptr:20512 report.mem.mi.classweave_client
2026-03-26 16:53:07.861 20512-20512 assweave_client         report.mem.mi.classweave_client      I  Late-enabling -Xcheck:jni
2026-03-26 16:53:08.135 20512-20512 System.err              report.mem.mi.classweave_client      W  android.system.ErrnoException: open failed: ENOENT (No such file or directory)
2026-03-26 16:53:08.136 20512-20512 System.err              report.mem.mi.classweave_client      W  	at libcore.io.Linux.open(Native Method)
2026-03-26 16:53:08.136 20512-20512 System.err              report.mem.mi.classweave_client      W  	at libcore.io.ForwardingOs.open(ForwardingOs.java:563)
2026-03-26 16:53:08.136 20512-20512 System.err              report.mem.mi.classweave_client      W  	at libcore.io.BlockGuardOs.open(BlockGuardOs.java:274)
2026-03-26 16:53:08.136 20512-20512 System.err              report.mem.mi.classweave_client      W  	at libcore.io.ForwardingOs.open(ForwardingOs.java:563)
2026-03-26 16:53:08.136 20512-20512 System.err              report.mem.mi.classweave_client      W  	at android.app.ActivityThread$AndroidOs.open(ActivityThread.java:8381)
2026-03-26 16:53:08.136 20512-20512 System.err              report.mem.mi.classweave_client      W  	at android.system.Os.open(Os.java:494)
2026-03-26 16:53:08.136 20512-20512 System.err              report.mem.mi.classweave_client      W  	at android.os.perfdebug.PerfDebugMonitorImpl.monitorVersionControl(PerfDebugMonitorImpl.java:206)
2026-03-26 16:53:08.136 20512-20512 System.err              report.mem.mi.classweave_client      W  	at android.os.perfdebug.PerfDebugMonitorImpl.prepareMonitor(PerfDebugMonitorImpl.java:187)
2026-03-26 16:53:08.136 20512-20512 System.err              report.mem.mi.classweave_client      W  	at android.app.ActivityThread.main(ActivityThread.java:8468)
2026-03-26 16:53:08.136 20512-20512 System.err              report.mem.mi.classweave_client      W  	at java.lang.reflect.Method.invoke(Native Method)
2026-03-26 16:53:08.136 20512-20512 System.err              report.mem.mi.classweave_client      W  	at com.android.internal.os.RuntimeInit$MethodAndArgsCaller.run(RuntimeInit.java:561)
2026-03-26 16:53:08.136 20512-20512 System.err              report.mem.mi.classweave_client      W  	at com.android.internal.os.ZygoteInit.main(ZygoteInit.java:954)
2026-03-26 16:53:08.137 20512-20512 MessageMonitor          report.mem.mi.classweave_client      I  Load libmiui_runtime
2026-03-26 16:53:08.182 20512-20512 Compatibil...geReporter report.mem.mi.classweave_client      D  Compat change id reported: 171979766; UID 10166; state: ENABLED
2026-03-26 16:53:08.190 20512-20575 AppScoutStateMachine    report.mem.mi.classweave_client      D  20512-ScoutStateMachinecreated
2026-03-26 16:53:08.194 20512-20512 ziparchive              report.mem.mi.classweave_client      W  Unable to open '/data/app/~~3xUUODQlXUTyGzlhUM_8Bg==/report.mem.mi.classweave_client-14nOx5plX28mTsBYGr2UnQ==/base.dm': No such file or directory
2026-03-26 16:53:08.194 20512-20512 ziparchive              report.mem.mi.classweave_client      W  Unable to open '/data/app/~~3xUUODQlXUTyGzlhUM_8Bg==/report.mem.mi.classweave_client-14nOx5plX28mTsBYGr2UnQ==/base.dm': No such file or directory
2026-03-26 16:53:08.302 20512-20512 Perf                    report.mem.mi.classweave_client      I  Connecting to perf service.
2026-03-26 16:53:08.311 20512-20512 GraphicsEnvironment     report.mem.mi.classweave_client      V  ANGLE Developer option for 'report.mem.mi.classweave_client' set to: 'default'
2026-03-26 16:53:08.311 20512-20512 GraphicsEnvironment     report.mem.mi.classweave_client      V  ANGLE GameManagerService for report.mem.mi.classweave_client: false
2026-03-26 16:53:08.312 20512-20512 GraphicsEnvironment     report.mem.mi.classweave_client      V  App is not on the allowlist for updatable production driver.
2026-03-26 16:53:08.317 20512-20512 ForceDarkHelperStubImpl report.mem.mi.classweave_client      I  initialize for report.mem.mi.classweave_client , ForceDarkOrigin
2026-03-26 16:53:08.318 20512-20512 assweave_client         report.mem.mi.classweave_client      D  JNI_OnLoad success
2026-03-26 16:53:08.318 20512-20512 MiuiForceDarkConfig     report.mem.mi.classweave_client      I  setConfig density:2.750000, mainRule:0, secondaryRule:0, tertiaryRule:0
2026-03-26 16:53:08.322 20512-20512 NetworkSecurityConfig   report.mem.mi.classweave_client      D  No Network Security Config specified, using platform default
2026-03-26 16:53:08.323 20512-20512 NetworkSecurityConfig   report.mem.mi.classweave_client      D  No Network Security Config specified, using platform default
2026-03-26 16:53:08.393 20512-20512 libc                    report.mem.mi.classweave_client      W  Access denied finding property "ro.vendor.df.effect.conflict"
2026-03-26 16:53:08.409 20512-20623 ResourceExtractor       report.mem.mi.classweave_client      I  Resource version mismatch res_timestamp-1-1774515187404
2026-03-26 16:53:08.419 20512-20620 FlutterJNI              report.mem.mi.classweave_client      D  Beginning load of flutter...
2026-03-26 16:53:08.439 20512-20620 FlutterJNI              report.mem.mi.classweave_client      D  flutter (null) was loaded normally!
2026-03-26 16:53:08.522 20512-20607 ViewContentFactory      report.mem.mi.classweave_client      D  initViewContentFetcherClass
2026-03-26 16:53:08.522 20512-20607 ViewContentFactory      report.mem.mi.classweave_client      D  getInterceptorPackageInfo
2026-03-26 16:53:08.528 20512-20607 ViewContentFactory      report.mem.mi.classweave_client      D  getInitialApplication took 5ms
2026-03-26 16:53:08.528 20512-20607 ViewContentFactory      report.mem.mi.classweave_client      D  packageInfo.packageName: com.miui.catcherpatch
2026-03-26 16:53:08.542 20512-20607 ViewContentFactory      report.mem.mi.classweave_client      D  initViewContentFetcherClass took 20ms
2026-03-26 16:53:08.542 20512-20607 ContentCatcher          report.mem.mi.classweave_client      I  ViewContentFetcher : ViewContentFetcher
2026-03-26 16:53:08.542 20512-20607 ViewContentFactory      report.mem.mi.classweave_client      D  createInterceptor took 21ms
2026-03-26 16:53:08.544 20512-20607 ContentCatcherManager   report.mem.mi.classweave_client      E  failed to get ContentCatcherService.
2026-03-26 16:53:08.544 20512-20607 ContentCatcherManager   report.mem.mi.classweave_client      E  failed to get ContentCatcherService.
2026-03-26 16:53:08.725 20512-20623 ResourceExtractor       report.mem.mi.classweave_client      I  Extracted baseline resource assets/flutter_assets/kernel_blob.bin
2026-03-26 16:53:08.727 20512-20623 ResourceExtractor       report.mem.mi.classweave_client      I  Extracted baseline resource assets/flutter_assets/vm_snapshot_data
2026-03-26 16:53:08.795 20512-20623 ResourceExtractor       report.mem.mi.classweave_client      I  Extracted baseline resource assets/flutter_assets/isolate_snapshot_data
2026-03-26 16:53:08.811 20512-20512 assweave_client         report.mem.mi.classweave_client      W  Accessing hidden method Landroid/window/BackEvent;->getTouchX()F (blocked, linking, denied)
2026-03-26 16:53:08.811 20512-20512 assweave_client         report.mem.mi.classweave_client      W  Accessing hidden method Landroid/window/BackEvent;->getTouchY()F (blocked, linking, denied)
2026-03-26 16:53:08.811 20512-20512 assweave_client         report.mem.mi.classweave_client      W  Accessing hidden method Landroid/window/BackEvent;->getProgress()F (blocked, linking, denied)
2026-03-26 16:53:08.811 20512-20512 assweave_client         report.mem.mi.classweave_client      W  Accessing hidden method Landroid/window/BackEvent;->getSwipeEdge()I (blocked, linking, denied)
2026-03-26 16:53:08.811 20512-20512 assweave_client         report.mem.mi.classweave_client      W  Accessing hidden method Landroid/window/BackEvent;->getProgress()F (blocked, linking, denied)
2026-03-26 16:53:08.811 20512-20512 assweave_client         report.mem.mi.classweave_client      W  Accessing hidden method Landroid/window/BackEvent;->getSwipeEdge()I (blocked, linking, denied)
2026-03-26 16:53:08.815 20512-20512 assweave_client         report.mem.mi.classweave_client      W  type=1400 audit(0.0:33348): avc: denied { read } for name="max_map_count" dev="proc" ino=7311558 scontext=u:r:untrusted_app:s0:c166,c256,c512,c768 tcontext=u:object_r:proc_max_map_count:s0 tclass=file permissive=0 app=report.mem.mi.classweave_client
2026-03-26 16:53:08.837 20512-20732 vulkan                  report.mem.mi.classweave_client      D  searching for layers in '/data/app/~~3xUUODQlXUTyGzlhUM_8Bg==/report.mem.mi.classweave_client-14nOx5plX28mTsBYGr2UnQ==/lib/arm64'
2026-03-26 16:53:08.837 20512-20732 vulkan                  report.mem.mi.classweave_client      D  searching for layers in '/data/app/~~3xUUODQlXUTyGzlhUM_8Bg==/report.mem.mi.classweave_client-14nOx5plX28mTsBYGr2UnQ==/base.apk!/lib/arm64-v8a'
2026-03-26 16:53:08.841 20512-20732 vulkan                  report.mem.mi.classweave_client      D  added global layer 'VK_LAYER_KHRONOS_validation' from library '/data/app/~~3xUUODQlXUTyGzlhUM_8Bg==/report.mem.mi.classweave_client-14nOx5plX28mTsBYGr2UnQ==/base.apk!/lib/arm64-v8a/libVkLayer_khronos_validation.so'
2026-03-26 16:53:08.853 20512-20732 AdrenoVK-0              report.mem.mi.classweave_client      I  ===== BEGIN DUMP OF OVERRIDDEN SETTINGS =====
2026-03-26 16:53:08.853 20512-20732 AdrenoVK-0              report.mem.mi.classweave_client      I  ===== END DUMP OF OVERRIDDEN SETTINGS =====
2026-03-26 16:53:08.853 20512-20732 AdrenoVK-0              report.mem.mi.classweave_client      I  QUALCOMM build          : db3d445dbc, Ia06b22fa1a
                                                                                                    Build Date              : 10/04/21
                                                                                                    Shader Compiler Version : EV031.32.02.16
                                                                                                    Local Branch            : 
                                                                                                    Remote Branch           : 
                                                                                                    Remote Branch           : 
                                                                                                    Reconstruct Branch      : 
2026-03-26 16:53:08.853 20512-20732 AdrenoVK-0              report.mem.mi.classweave_client      I  Build Config            : S P 10.0.7 AArch64
2026-03-26 16:53:08.853 20512-20732 AdrenoVK-0              report.mem.mi.classweave_client      I  Driver Path             : /vendor/lib64/hw/vulkan.adreno.so
2026-03-26 16:53:08.859 20512-20732 flutter                 report.mem.mi.classweave_client      I  [IMPORTANT:flutter/shell/platform/android/android_context_vk_impeller.cc(62)] Using the Impeller rendering backend (Vulkan).
2026-03-26 16:53:08.873 20512-20732 AdrenoGLES-0            report.mem.mi.classweave_client      I  QUALCOMM build                   : db3d445dbc, Ia06b22fa1a
                                                                                                    Build Date                       : 10/04/21
                                                                                                    OpenGL ES Shader Compiler Version: EV031.32.02.16
                                                                                                    Local Branch                     : 
                                                                                                    Remote Branch                    : 
                                                                                                    Remote Branch                    : 
                                                                                                    Reconstruct Branch               : 
2026-03-26 16:53:08.873 20512-20732 AdrenoGLES-0            report.mem.mi.classweave_client      I  Build Config                     : S P 10.0.7 AArch64
2026-03-26 16:53:08.873 20512-20732 AdrenoGLES-0            report.mem.mi.classweave_client      I  Driver Path                      : /vendor/lib64/egl/libGLESv2_adreno.so
2026-03-26 16:53:08.877 20512-20732 AdrenoGLES-0            report.mem.mi.classweave_client      I  PFP: 0x016dd093, ME: 0x00000000
2026-03-26 16:53:08.885 20512-20732 libc                    report.mem.mi.classweave_client      W  Access denied finding property "vendor.migl.debug"
2026-03-26 16:53:08.889 20512-20732 flutter                 report.mem.mi.classweave_client      I  [IMPORTANT:flutter/shell/platform/android/android_context_gl_impeller.cc(104)] Using the Impeller rendering backend (OpenGLES).
2026-03-26 16:53:08.942 20512-20774 flutter                 report.mem.mi.classweave_client      I  The Dart VM service is listening on http://127.0.0.1:43255/8VquVRgpuNo=/
2026-03-26 16:53:09.045 20512-20512 NearbyConnections       report.mem.mi.classweave_client      D  NfcDispatcher created.
2026-03-26 16:53:09.046 20512-20512 CW-Nearby               report.mem.mi.classweave_client      I  Plugin registered
2026-03-26 16:53:09.070 20512-20512 assweave_client         report.mem.mi.classweave_client      W  Accessing hidden method Landroid/view/accessibility/AccessibilityNodeInfo;->getSourceNodeId()J (unsupported,test-api, reflection, allowed)
2026-03-26 16:53:09.070 20512-20512 assweave_client         report.mem.mi.classweave_client      W  Accessing hidden method Landroid/view/accessibility/AccessibilityRecord;->getSourceNodeId()J (unsupported, reflection, allowed)
2026-03-26 16:53:09.070 20512-20512 assweave_client         report.mem.mi.classweave_client      W  Accessing hidden field Landroid/view/accessibility/AccessibilityNodeInfo;->mChildNodeIds:Landroid/util/LongArray; (unsupported, reflection, allowed)
2026-03-26 16:53:09.070 20512-20512 assweave_client         report.mem.mi.classweave_client      W  Accessing hidden method Landroid/util/LongArray;->get(I)J (unsupported, reflection, allowed)
2026-03-26 16:53:09.079 20512-20512 FlutterRenderer         report.mem.mi.classweave_client      D  Width is zero. 0,0
2026-03-26 16:53:09.081 20512-20512 IS_CTS_MODE             report.mem.mi.classweave_client      D  false
2026-03-26 16:53:09.081 20512-20512 MULTI_WINDOW_ENABLED    report.mem.mi.classweave_client      D  false
2026-03-26 16:53:09.083 20512-20512 DecorView[]             report.mem.mi.classweave_client      D  getWindowModeFromSystem  windowmode is 1
2026-03-26 16:53:09.086 20512-20512 Activity                report.mem.mi.classweave_client      W  PerfMonitor: Slow Operation: Activity report.mem.mi.classweave_client/.MainActivity onCreate took 722ms
2026-03-26 16:53:09.088 20512-20512 NearbyConnections       report.mem.mi.classweave_client      D  Activity is visible.
2026-03-26 16:53:09.088 20512-20512 NearbyConnections       report.mem.mi.classweave_client      D  Invalidating dispatch state.
2026-03-26 16:53:09.088 20512-20512 NearbyConnections       report.mem.mi.classweave_client      D  Stopping NFC dispatching.
2026-03-26 16:53:09.088 20512-20512 NearbyConnections       report.mem.mi.classweave_client      D  Can't stop NFC dispatching. Not dispatching.
2026-03-26 16:53:09.106 20512-20512 DecorView[]             report.mem.mi.classweave_client      D  getWindowModeFromSystem  windowmode is 1
2026-03-26 16:53:09.106 20512-20512 DecorView[]             report.mem.mi.classweave_client      D  updateDecorCaptionStatus windowMode is 1
2026-03-26 16:53:09.656 20512-20512 flutter                 report.mem.mi.classweave_client      I  [Nearby-Dart] EventChannel listener attached
2026-03-26 16:53:09.920 20512-20512 Looper                  report.mem.mi.classweave_client      W  PerfMonitor looperActivity : package=report.mem.mi.classweave_client/.MainActivity time=0ms latency=1734ms running=0ms  procState=-1  historyMsgCount=2 (msgIndex=2 wall=764ms seq=4 running=309ms runnable=1ms late=161ms h=android.app.ActivityThread$H w=159)
2026-03-26 16:53:09.945 20512-20512 FramePredict            report.mem.mi.classweave_client      D  FramePredict init: false
2026-03-26 16:53:09.945 20512-20512 Choreographer           report.mem.mi.classweave_client      I  Skipped 144 frames!  The application may be doing too much work on its main thread.
2026-03-26 16:53:09.989 20512-20512 FlutterRenderer         report.mem.mi.classweave_client      D  Width is zero. 0,0
2026-03-26 16:53:10.012 20512-20512 DecorView[]             report.mem.mi.classweave_client      D  getWindowModeFromSystem  windowmode is 1
2026-03-26 16:53:10.012 20512-20512 DecorView[]             report.mem.mi.classweave_client      D  updateDecorCaptionStatus windowMode is 1
2026-03-26 16:53:10.019 20512-20512 FlutterJNI              report.mem.mi.classweave_client      D  Sending viewport metrics to the engine.
2026-03-26 16:53:10.023 20512-20603 libEGL                  report.mem.mi.classweave_client      E  pre_cache appList: ,,,
2026-03-26 16:53:10.024 20512-20512 VRI[MainActivity]       report.mem.mi.classweave_client      D  vri.reportNextDraw android.view.ViewRootImpl.performTraversals:4013 android.view.ViewRootImpl.doTraversal:2725 android.view.ViewRootImpl$TraversalRunnable.run:9812 android.view.Choreographer$CallbackRecord.run:1505 android.view.Choreographer$CallbackRecord.run:1513 
2026-03-26 16:53:10.024 20512-20512 SurfaceView             report.mem.mi.classweave_client      D  UPDATE null, mIsCastMode = false
2026-03-26 16:53:10.030 20512-20732 libEGL                  report.mem.mi.classweave_client      E  pre_cache appList: ,,,
2026-03-26 16:53:10.619 20512-20512 Looper                  report.mem.mi.classweave_client      W  PerfMonitor doFrame : time=673ms vsyncFrame=0 latency=1609ms procState=-1 historyMsgCount=4 (msgIndex=2 wall=764ms seq=4 running=309ms runnable=1ms late=161ms h=android.app.ActivityThread$H w=159)
2026-03-26 16:53:10.622 20512-20512 System                  report.mem.mi.classweave_client      W  ClassLoader referenced unknown path: 
2026-03-26 16:53:10.631 20512-20512 SurfaceView             report.mem.mi.classweave_client      D  UPDATE Surface(name=SurfaceView[report.mem.mi.classweave_client/report.mem.mi.classweave_client.MainActivity])/@0x20d1aa8, mIsProjectionMode = false
2026-03-26 16:53:10.633 20512-20512 NearbyConnections       report.mem.mi.classweave_client      D  Activity is hidden.
2026-03-26 16:53:10.633 20512-20512 NearbyConnections       report.mem.mi.classweave_client      D  Invalidating dispatch state.
2026-03-26 16:53:10.633 20512-20512 NearbyConnections       report.mem.mi.classweave_client      D  Stopping NFC dispatching.
2026-03-26 16:53:10.633 20512-20512 NearbyConnections       report.mem.mi.classweave_client      D  Can't stop NFC dispatching. Not dispatching.
2026-03-26 16:53:10.635 20512-20607 ContentCatcherManager   report.mem.mi.classweave_client      E  failed to get ContentCatcherService.
2026-03-26 16:53:10.651 20512-20512 MiuiMagicP...ubHeadImpl report.mem.mi.classweave_client      W  MiuiMagicPointerUtilsStubHeadImpl has been initialized !!
2026-03-26 16:53:10.662 20512-20607 ViewContentFactory      report.mem.mi.classweave_client      D  initViewContentFetcherClass
2026-03-26 16:53:10.662 20512-20607 ContentCatcher          report.mem.mi.classweave_client      I  ViewContentFetcher : ViewContentFetcher
2026-03-26 16:53:10.662 20512-20607 ViewContentFactory      report.mem.mi.classweave_client      D  createInterceptor took 0ms
2026-03-26 16:53:10.663 20512-20607 ContentCatcherManager   report.mem.mi.classweave_client      E  failed to get ContentCatcherService.
2026-03-26 16:53:10.664 20512-20607 ContentCatcherManager   report.mem.mi.classweave_client      E  failed to get ContentCatcherService.
2026-03-26 16:53:10.670 20512-21172 AdrenoVK-0              report.mem.mi.classweave_client      I  QUALCOMM build          : db3d445dbc, Ia06b22fa1a
                                                                                                    Build Date              : 10/04/21
                                                                                                    Shader Compiler Version : EV031.32.02.16
                                                                                                    Local Branch            : 
                                                                                                    Remote Branch           : 
                                                                                                    Remote Branch           : 
                                                                                                    Reconstruct Branch      : 
2026-03-26 16:53:10.670 20512-21172 AdrenoVK-0              report.mem.mi.classweave_client      I  Build Config            : S P 10.0.7 AArch64
2026-03-26 16:53:10.670 20512-21172 AdrenoVK-0              report.mem.mi.classweave_client      I  Driver Path             : /vendor/lib64/hw/vulkan.adreno.so
2026-03-26 16:53:10.674 20512-21172 flutter                 report.mem.mi.classweave_client      I  [IMPORTANT:flutter/shell/platform/android/android_context_vk_impeller.cc(62)] Using the Impeller rendering backend (Vulkan).
2026-03-26 16:53:10.681 20512-21172 flutter                 report.mem.mi.classweave_client      I  [IMPORTANT:flutter/shell/platform/android/android_context_gl_impeller.cc(104)] Using the Impeller rendering backend (OpenGLES).
2026-03-26 16:53:10.847 20512-20512 NearbyConnections       report.mem.mi.classweave_client      D  NfcDispatcher created.
2026-03-26 16:53:10.847 20512-20512 CW-Nearby               report.mem.mi.classweave_client      I  Plugin registered
2026-03-26 16:53:10.858 20512-20512 FlutterRenderer         report.mem.mi.classweave_client      D  Width is zero. 0,0
2026-03-26 16:53:10.859 20512-20512 IS_CTS_MODE             report.mem.mi.classweave_client      D  false
2026-03-26 16:53:10.859 20512-20512 MULTI_WINDOW_ENABLED    report.mem.mi.classweave_client      D  false
2026-03-26 16:53:10.860 20512-20512 DecorView[]             report.mem.mi.classweave_client      D  getWindowModeFromSystem  windowmode is 1
2026-03-26 16:53:10.862 20512-20512 NearbyConnections       report.mem.mi.classweave_client      D  Activity is visible.
2026-03-26 16:53:10.862 20512-20512 NearbyConnections       report.mem.mi.classweave_client      D  Invalidating dispatch state.
2026-03-26 16:53:10.862 20512-20512 NearbyConnections       report.mem.mi.classweave_client      D  Stopping NFC dispatching.
2026-03-26 16:53:10.862 20512-20512 NearbyConnections       report.mem.mi.classweave_client      D  Can't stop NFC dispatching. Not dispatching.
2026-03-26 16:53:10.868 20512-20512 DecorView[]             report.mem.mi.classweave_client      D  getWindowModeFromSystem  windowmode is 1
2026-03-26 16:53:10.868 20512-20512 DecorView[]             report.mem.mi.classweave_client      D  updateDecorCaptionStatus windowMode is 1
2026-03-26 16:53:10.872 20512-20512 Looper                  report.mem.mi.classweave_client      W  PerfMonitor looperActivity : package=report.mem.mi.classweave_client/.MainActivity time=243ms latency=2050ms running=224ms  procState=-1  historyMsgCount=7 (msgIndex=1 wall=764ms seq=4 running=309ms runnable=1ms late=161ms h=android.app.ActivityThread$H w=159) (msgIndex=4 wall=673ms seq=7 running=66ms runnable=2ms late=1609ms h=android.view.Choreographer$FrameHandler c=android.view.Choreographer$FrameDisplayEventReceiver)
2026-03-26 16:53:11.345 20512-20512 flutter                 report.mem.mi.classweave_client      I  [Nearby-Dart] EventChannel listener attached
2026-03-26 16:53:11.650 20512-20512 flutter                 report.mem.mi.classweave_client      I  [Nearby-Dart] startDiscovery
2026-03-26 16:53:11.654 20512-20512 flutter                 report.mem.mi.classweave_client      I  [Session] Transport state: TransportState.discovering (phase: SessionPhase.disconnected, wantConnect: false)
2026-03-26 16:53:11.654 20512-20512 FlutterJNI              report.mem.mi.classweave_client      W  Tried to send a platform message response, but FlutterJNI was detached from native C++. Could not send. Response ID: 1
2026-03-26 16:53:11.719 20512-20512 FlutterJNI              report.mem.mi.classweave_client      W  Tried to send a platform message response, but FlutterJNI was detached from native C++. Could not send. Response ID: 4
2026-03-26 16:53:11.727 20512-20512 FlutterJNI              report.mem.mi.classweave_client      W  Tried to send a platform message response, but FlutterJNI was detached from native C++. Could not send. Response ID: 5
2026-03-26 16:53:11.727 20512-20512 CW-Nearby               report.mem.mi.classweave_client      I  EventChannel onListen — sink ready
2026-03-26 16:53:11.727 20512-20512 FlutterJNI              report.mem.mi.classweave_client      W  Tried to send a platform message response, but FlutterJNI was detached from native C++. Could not send. Response ID: 6
2026-03-26 16:53:11.728 20512-20512 Choreographer           report.mem.mi.classweave_client      I  Skipped 156 frames!  The application may be doing too much work on its main thread.
2026-03-26 16:53:11.730 20512-20512 FlutterRenderer         report.mem.mi.classweave_client      D  Width is zero. 0,0
2026-03-26 16:53:11.746 20512-20512 FlutterJNI              report.mem.mi.classweave_client      D  Sending viewport metrics to the engine.
2026-03-26 16:53:11.751 20512-20512 VRI[MainActivity]       report.mem.mi.classweave_client      D  vri.reportNextDraw android.view.ViewRootImpl.performTraversals:4013 android.view.ViewRootImpl.doTraversal:2725 android.view.ViewRootImpl$TraversalRunnable.run:9812 android.view.Choreographer$CallbackRecord.run:1505 android.view.Choreographer$CallbackRecord.run:1513 
2026-03-26 16:53:11.751 20512-20512 SurfaceView             report.mem.mi.classweave_client      D  UPDATE null, mIsCastMode = false
2026-03-26 16:53:11.815 20512-20512 Looper                  report.mem.mi.classweave_client      W  PerfMonitor doFrame : time=88ms vsyncFrame=0 latency=1735ms procState=-1 historyMsgCount=17 (msgIndex=1 wall=673ms seq=7 running=66ms runnable=2ms late=1609ms h=android.view.Choreographer$FrameHandler c=android.view.Choreographer$FrameDisplayEventReceiver)
2026-03-26 16:53:11.860 20512-20512 CW-Nearby               report.mem.mi.classweave_client      I  EventChannel onListen — sink ready
2026-03-26 16:53:11.863 20512-21172 libboost                report.mem.mi.classweave_client      E  fail to open node: No such file or directory
2026-03-26 16:53:11.863 20512-20512 CW-Nearby               report.mem.mi.classweave_client      D  MethodChannel call: startDiscovery
2026-03-26 16:53:11.864 20512-20512 CW-Nearby               report.mem.mi.classweave_client      I  Requesting 5 permissions before discovery
2026-03-26 16:53:11.887 20512-20591 assweave_client         report.mem.mi.classweave_client      I  ProcessProfilingInfo new_methods=2134 is saved saved_to_disk=1 resolve_classes_delay=8000
2026-03-26 16:53:11.903 20512-20512 DecorView[]             report.mem.mi.classweave_client      D  getWindowModeFromSystem  windowmode is 1
2026-03-26 16:53:11.903 20512-20512 DecorView[]             report.mem.mi.classweave_client      D  updateDecorCaptionStatus windowMode is 1
2026-03-26 16:53:11.908 20512-20512 FlutterJNI              report.mem.mi.classweave_client      D  Sending viewport metrics to the engine.
2026-03-26 16:53:11.908 20512-20512 VRI[MainActivity]       report.mem.mi.classweave_client      D  vri.reportNextDraw android.view.ViewRootImpl.performTraversals:4013 android.view.ViewRootImpl.doTraversal:2725 android.view.ViewRootImpl$TraversalRunnable.run:9812 android.view.Choreographer$CallbackRecord.run:1505 android.view.Choreographer$CallbackRecord.run:1513 
2026-03-26 16:53:11.909 20512-20512 SurfaceView             report.mem.mi.classweave_client      D  UPDATE Surface(name=SurfaceView[report.mem.mi.classweave_client/report.mem.mi.classweave_client.MainActivity])/@0x6fef1dd, mIsProjectionMode = false
2026-03-26 16:53:11.909 20512-20512 VRI[MainActivity]       report.mem.mi.classweave_client      D  vri.Setup new sync id=0 syncSeqId=0
2026-03-26 16:53:11.912 20512-20603 assweave_client         report.mem.mi.classweave_client      D  MiuiProcessManagerServiceStub setSchedFifo
2026-03-26 16:53:11.912 20512-20603 MiuiProcessManagerImpl  report.mem.mi.classweave_client      I  setSchedFifo pid:20512, mode:3
2026-03-26 16:53:11.921 20512-20603 perf_hint               report.mem.mi.classweave_client      E  Session creation failed, mPreferredRateNanos: -1
2026-03-26 16:53:11.922 20512-20512 VRI[MainActivity]       report.mem.mi.classweave_client      D  vri.reportDrawFinished syncSeqId=0 android.view.ViewRootImpl.lambda$createSyncIfNeeded$4$android-view-ViewRootImpl:4081 android.view.ViewRootImpl$$ExternalSyntheticLambda2.run:6 android.os.Handler.handleCallback:942 android.os.Handler.dispatchMessage:99 android.os.Looper.loopOnce:211 
2026-03-26 16:53:11.974 20512-20512 DecorView[]             report.mem.mi.classweave_client      D  getWindowModeFromSystem  windowmode is 1
2026-03-26 16:53:11.974 20512-20512 DecorView[]             report.mem.mi.classweave_client      D  updateDecorCaptionStatus windowMode is 1
2026-03-26 16:53:11.981 20512-20512 FlutterJNI              report.mem.mi.classweave_client      D  Sending viewport metrics to the engine.
2026-03-26 16:53:11.985 20512-20512 DecorView[]             report.mem.mi.classweave_client      D  onWindowFocusChanged hasWindowFocus false
2026-03-26 16:53:12.005 20512-20512 FlutterJNI              report.mem.mi.classweave_client      D  Sending viewport metrics to the engine.
2026-03-26 16:53:15.109 20512-21404 ProfileInstaller        report.mem.mi.classweave_client      D  Installing profile for report.mem.mi.classweave_client
2026-03-26 16:53:18.627 20512-20512 Compatibil...geReporter report.mem.mi.classweave_client      D  Compat change id reported: 78294732; UID 10166; state: ENABLED
2026-03-26 16:53:18.628 20512-20512 CW-Nearby               report.mem.mi.classweave_client      I  All permissions granted, starting discovery
2026-03-26 16:53:18.644 20512-20512 NearbyConnections       report.mem.mi.classweave_client      D  NFC discovery stopped.
2026-03-26 16:53:18.644 20512-20512 NearbyConnections       report.mem.mi.classweave_client      D  Invalidating dispatch state.
2026-03-26 16:53:18.644 20512-20512 NearbyConnections       report.mem.mi.classweave_client      D  Stopping NFC dispatching.
2026-03-26 16:53:18.644 20512-20512 NearbyConnections       report.mem.mi.classweave_client      D  Can't stop NFC dispatching. Not dispatching.
2026-03-26 16:53:18.646 20512-20512 DecorView[]             report.mem.mi.classweave_client      D  onWindowFocusChanged hasWindowFocus true
2026-03-26 16:53:18.646 20512-20512 HandWritingStubImpl     report.mem.mi.classweave_client      I  refreshLastKeyboardType: 1
2026-03-26 16:53:18.646 20512-20512 HandWritingStubImpl     report.mem.mi.classweave_client      I  getCurrentKeyboardType: 1
2026-03-26 16:53:18.659 20512-20512 HandWritingStubImpl     report.mem.mi.classweave_client      I  getCurrentKeyboardType: 1
2026-03-26 16:53:18.677 20512-20512 FlutterJNI              report.mem.mi.classweave_client      D  Sending viewport metrics to the engine.
2026-03-26 16:53:18.991 20512-20512 NearbyConnections       report.mem.mi.classweave_client      D  NFC discovery started.
2026-03-26 16:53:18.992 20512-20512 NearbyConnections       report.mem.mi.classweave_client      D  Invalidating dispatch state.
2026-03-26 16:53:18.992 20512-20512 NearbyConnections       report.mem.mi.classweave_client      D  Starting NFC dispatching.
2026-03-26 16:53:18.992 20512-20512 NearbyConnections       report.mem.mi.classweave_client      D  Cannot dispatch NFC events. NFC is not supported.
2026-03-26 16:53:18.993 20512-20512 CW-Nearby               report.mem.mi.classweave_client      I  Discovery started (service=com.classweave.bridge)
2026-03-26 16:53:33.610 20512-20557 assweave_client         report.mem.mi.classweave_client      W  Cleared Reference was only reachable from finalizer (only reported once)
2026-03-26 16:53:33.612 20512-20557 assweave_client         report.mem.mi.classweave_client      I  This is non sticky GC, maxfree is 8388608 minfree is 2097152
2026-03-26 16:53:36.919 20512-20512 DecorView[]             report.mem.mi.classweave_client      D  onWindowFocusChanged hasWindowFocus false
2026-03-26 16:53:37.564 20512-20512 NearbyConnections       report.mem.mi.classweave_client      D  Activity is hidden.
2026-03-26 16:53:37.564 20512-20512 NearbyConnections       report.mem.mi.classweave_client      D  Invalidating dispatch state.
2026-03-26 16:53:37.564 20512-20512 NearbyConnections       report.mem.mi.classweave_client      D  Stopping NFC dispatching.
2026-03-26 16:53:37.564 20512-20512 NearbyConnections       report.mem.mi.classweave_client      D  Can't stop NFC dispatching. Not dispatching.
2026-03-26 16:53:37.637 20512-20512 NearbyConnections       report.mem.mi.classweave_client      D  Activity is visible.
2026-03-26 16:53:37.637 20512-20512 NearbyConnections       report.mem.mi.classweave_client      D  Invalidating dispatch state.
2026-03-26 16:53:37.637 20512-20512 NearbyConnections       report.mem.mi.classweave_client      D  Starting NFC dispatching.
2026-03-26 16:53:37.637 20512-20512 NearbyConnections       report.mem.mi.classweave_client      D  Cannot dispatch NFC events. NFC is not supported.
2026-03-26 16:53:37.646 20512-20575 AppScoutStateMachine    report.mem.mi.classweave_client      D  20512-ScoutStateMachinecreated
2026-03-26 16:53:37.677 20512-20512 VRI[MainActivity]       report.mem.mi.classweave_client      D  vri.reportNextDraw android.view.ViewRootImpl.performTraversals:4013 android.view.ViewRootImpl.doTraversal:2725 android.view.ViewRootImpl$TraversalRunnable.run:9812 android.view.Choreographer$CallbackRecord.run:1505 android.view.Choreographer$CallbackRecord.run:1513 
2026-03-26 16:53:37.677 20512-20512 SurfaceView             report.mem.mi.classweave_client      D  UPDATE Surface(name=SurfaceView[report.mem.mi.classweave_client/report.mem.mi.classweave_client.MainActivity])/@0x446d05a, mIsProjectionMode = false
2026-03-26 16:53:37.677 20512-20512 VRI[MainActivity]       report.mem.mi.classweave_client      D  vri.Setup new sync id=1 syncSeqId=0
2026-03-26 16:53:37.694 20512-20512 VRI[MainActivity]       report.mem.mi.classweave_client      D  vri.reportDrawFinished syncSeqId=0 android.view.ViewRootImpl.lambda$createSyncIfNeeded$4$android-view-ViewRootImpl:4081 android.view.ViewRootImpl$$ExternalSyntheticLambda2.run:6 android.os.Handler.handleCallback:942 android.os.Handler.dispatchMessage:99 android.os.Looper.loopOnce:211 
2026-03-26 16:53:37.719 20512-20512 DecorView[]             report.mem.mi.classweave_client      D  onWindowFocusChanged hasWindowFocus true
2026-03-26 16:53:37.719 20512-20512 HandWritingStubImpl     report.mem.mi.classweave_client      I  refreshLastKeyboardType: 1
2026-03-26 16:53:37.719 20512-20512 HandWritingStubImpl     report.mem.mi.classweave_client      I  getCurrentKeyboardType: 1
2026-03-26 16:53:39.386 20512-20512 OnBackInvokedCallback   report.mem.mi.classweave_client      W  OnBackInvokedCallback is not enabled for the application.
                                                                                                    Set 'android:enableOnBackInvokedCallback="true"' in the application manifest.
2026-03-26 16:53:39.454 20512-20512 HandWritingStubImpl     report.mem.mi.classweave_client      I  refreshLastKeyboardType: 1
2026-03-26 16:53:39.456 20512-20512 HandWritingStubImpl     report.mem.mi.classweave_client      I  getCurrentKeyboardType: 1
2026-03-26 16:53:39.458 20512-20512 InputMethodManager      report.mem.mi.classweave_client      D  showSoftInput() view=io.flutter.embedding.android.FlutterView{4402186 VFE...... .F....ID 0,0-1080,2296 #1 aid=1073741824} flags=0 reason=SHOW_SOFT_INPUT
2026-03-26 16:53:39.483 20512-20512 InputMethodManager      report.mem.mi.classweave_client      D  showSoftInput() view=io.flutter.embedding.android.FlutterView{4402186 VFE...... .F....ID 0,0-1080,2296 #1 aid=1073741824} flags=0 reason=SHOW_SOFT_INPUT
2026-03-26 16:53:39.487 20512-20512 AssistStructure         report.mem.mi.classweave_client      I  Flattened final assist data: 472 bytes, containing 1 windows, 3 views
2026-03-26 16:53:39.524 20512-20512 OnBackInvokedCallback   report.mem.mi.classweave_client      W  OnBackInvokedCallback is not enabled for the application.
                                                                                                    Set 'android:enableOnBackInvokedCallback="true"' in the application manifest.
2026-03-26 16:53:39.635 20512-20512 InsetsController        report.mem.mi.classweave_client      D  show(ime(), fromIme=true)
2026-03-26 16:53:39.650 20512-20512 FlutterJNI              report.mem.mi.classweave_client      D  Sending viewport metrics to the engine.
2026-03-26 16:53:39.662 20512-20512 InsetsController        report.mem.mi.classweave_client      D  show(ime(), fromIme=true)
2026-03-26 16:53:39.691 20512-20512 FlutterJNI              report.mem.mi.classweave_client      D  Sending viewport metrics to the engine.
2026-03-26 16:53:39.693 20512-20512 FlutterJNI              report.mem.mi.classweave_client      D  Sending viewport metrics to the engine.
2026-03-26 16:53:39.705 20512-20512 FlutterJNI              report.mem.mi.classweave_client      D  Sending viewport metrics to the engine.
2026-03-26 16:53:39.727 20512-20512 FlutterJNI              report.mem.mi.classweave_client      D  Sending viewport metrics to the engine.
2026-03-26 16:53:39.737 20512-20512 FlutterJNI              report.mem.mi.classweave_client      D  Sending viewport metrics to the engine.
2026-03-26 16:53:39.753 20512-20512 FlutterJNI              report.mem.mi.classweave_client      D  Sending viewport metrics to the engine.
2026-03-26 16:53:39.759 20512-20512 FlutterJNI              report.mem.mi.classweave_client      D  Sending viewport metrics to the engine.
2026-03-26 16:53:39.775 20512-20512 FlutterJNI              report.mem.mi.classweave_client      D  Sending viewport metrics to the engine.
2026-03-26 16:53:39.781 20512-20512 FlutterJNI              report.mem.mi.classweave_client      D  Sending viewport metrics to the engine.
2026-03-26 16:53:39.796 20512-20512 FlutterJNI              report.mem.mi.classweave_client      D  Sending viewport metrics to the engine.
2026-03-26 16:53:39.804 20512-20512 FlutterJNI              report.mem.mi.classweave_client      D  Sending viewport metrics to the engine.
2026-03-26 16:53:39.820 20512-20512 FlutterJNI              report.mem.mi.classweave_client      D  Sending viewport metrics to the engine.
2026-03-26 16:53:39.825 20512-20512 FlutterJNI              report.mem.mi.classweave_client      D  Sending viewport metrics to the engine.
2026-03-26 16:53:39.840 20512-20512 FlutterJNI              report.mem.mi.classweave_client      D  Sending viewport metrics to the engine.
2026-03-26 16:53:39.848 20512-20512 FlutterJNI              report.mem.mi.classweave_client      D  Sending viewport metrics to the engine.
2026-03-26 16:53:39.864 20512-20512 FlutterJNI              report.mem.mi.classweave_client      D  Sending viewport metrics to the engine.
2026-03-26 16:53:39.870 20512-20512 FlutterJNI              report.mem.mi.classweave_client      D  Sending viewport metrics to the engine.
2026-03-26 16:53:39.883 20512-20512 FlutterJNI              report.mem.mi.classweave_client      D  Sending viewport metrics to the engine.
2026-03-26 16:53:39.892 20512-20512 FlutterJNI              report.mem.mi.classweave_client      D  Sending viewport metrics to the engine.
2026-03-26 16:53:39.906 20512-20512 FlutterJNI              report.mem.mi.classweave_client      D  Sending viewport metrics to the engine.
2026-03-26 16:53:39.914 20512-20512 FlutterJNI              report.mem.mi.classweave_client      D  Sending viewport metrics to the engine.
2026-03-26 16:53:39.932 20512-20512 FlutterJNI              report.mem.mi.classweave_client      D  Sending viewport metrics to the engine.
2026-03-26 16:53:39.937 20512-20512 FlutterJNI              report.mem.mi.classweave_client      D  Sending viewport metrics to the engine.
2026-03-26 16:53:39.950 20512-20512 FlutterJNI              report.mem.mi.classweave_client      D  Sending viewport metrics to the engine.
2026-03-26 16:53:39.959 20512-20512 FlutterJNI              report.mem.mi.classweave_client      D  Sending viewport metrics to the engine.
2026-03-26 16:53:39.975 20512-20512 FlutterJNI              report.mem.mi.classweave_client      D  Sending viewport metrics to the engine.
2026-03-26 16:53:39.976 20512-20512 FlutterJNI              report.mem.mi.classweave_client      D  Sending viewport metrics to the engine.
2026-03-26 16:53:39.980 20512-20512 FlutterJNI              report.mem.mi.classweave_client      D  Sending viewport metrics to the engine.
2026-03-26 16:53:40.000 20512-20556 assweave_client         report.mem.mi.classweave_client      I  Compiler allocated 4964KB to compile void android.view.ViewRootImpl.performTraversals()
2026-03-26 16:53:40.820 20512-20512 FlutterJNI              report.mem.mi.classweave_client      D  Sending viewport metrics to the engine.
2026-03-26 16:53:40.833 20512-20512 FlutterJNI              report.mem.mi.classweave_client      D  Sending viewport metrics to the engine.
2026-03-26 16:53:40.837 20512-20512 FlutterJNI              report.mem.mi.classweave_client      D  Sending viewport metrics to the engine.
2026-03-26 16:53:40.849 20512-20512 FlutterJNI              report.mem.mi.classweave_client      D  Sending viewport metrics to the engine.
2026-03-26 16:53:40.862 20512-20512 FlutterJNI              report.mem.mi.classweave_client      D  Sending viewport metrics to the engine.
2026-03-26 16:53:40.871 20512-20512 FlutterJNI              report.mem.mi.classweave_client      D  Sending viewport metrics to the engine.
2026-03-26 16:53:40.886 20512-20512 FlutterJNI              report.mem.mi.classweave_client      D  Sending viewport metrics to the engine.
2026-03-26 16:53:40.893 20512-20512 FlutterJNI              report.mem.mi.classweave_client      D  Sending viewport metrics to the engine.
2026-03-26 16:53:40.910 20512-20512 FlutterJNI              report.mem.mi.classweave_client      D  Sending viewport metrics to the engine.
2026-03-26 16:53:40.915 20512-20512 FlutterJNI              report.mem.mi.classweave_client      D  Sending viewport metrics to the engine.
2026-03-26 16:53:40.950 20512-20512 FlutterJNI              report.mem.mi.classweave_client      D  Sending viewport metrics to the engine.
2026-03-26 16:53:40.960 20512-20512 FlutterJNI              report.mem.mi.classweave_client      D  Sending viewport metrics to the engine.
2026-03-26 16:53:40.981 20512-20512 FlutterJNI              report.mem.mi.classweave_client      D  Sending viewport metrics to the engine.
2026-03-26 16:53:41.003 20512-20512 FlutterJNI              report.mem.mi.classweave_client      D  Sending viewport metrics to the engine.
2026-03-26 16:53:41.005 20512-20512 FlutterJNI              report.mem.mi.classweave_client      D  Sending viewport metrics to the engine.
2026-03-26 16:53:41.016 20512-20512 FlutterJNI              report.mem.mi.classweave_client      D  Sending viewport metrics to the engine.
2026-03-26 16:53:41.027 20512-20512 FlutterJNI              report.mem.mi.classweave_client      D  Sending viewport metrics to the engine.
2026-03-26 16:53:41.038 20512-20512 FlutterJNI              report.mem.mi.classweave_client      D  Sending viewport metrics to the engine.
2026-03-26 16:53:41.049 20512-20512 FlutterJNI              report.mem.mi.classweave_client      D  Sending viewport metrics to the engine.
2026-03-26 16:53:41.060 20512-20512 FlutterJNI              report.mem.mi.classweave_client      D  Sending viewport metrics to the engine.
2026-03-26 16:53:41.071 20512-20512 FlutterJNI              report.mem.mi.classweave_client      D  Sending viewport metrics to the engine.
2026-03-26 16:53:41.082 20512-20512 FlutterJNI              report.mem.mi.classweave_client      D  Sending viewport metrics to the engine.
2026-03-26 16:53:41.093 20512-20512 FlutterJNI              report.mem.mi.classweave_client      D  Sending viewport metrics to the engine.
2026-03-26 16:53:41.104 20512-20512 FlutterJNI              report.mem.mi.classweave_client      D  Sending viewport metrics to the engine.
2026-03-26 16:53:41.116 20512-20512 FlutterJNI              report.mem.mi.classweave_client      D  Sending viewport metrics to the engine.
2026-03-26 16:53:41.117 20512-20512 FlutterJNI              report.mem.mi.classweave_client      D  Sending viewport metrics to the engine.
2026-03-26 16:53:41.117 20512-20512 HandWritingStubImpl     report.mem.mi.classweave_client      I  getCurrentKeyboardType: 1
2026-03-26 16:53:44.355 20512-20512 InputTransport          report.mem.mi.classweave_client      W  PerfMonitor: 245ms so far, channel '527b1c4 report.mem.mi.classweave_client/report.mem.mi.classweave_client.MainActivity (client)' consumer ~ consumed montion event,seq=15042
2026-03-26 16:53:44.356 20512-20512 InputTransport          report.mem.mi.classweave_client      W  PerfMonitor: 246ms so far, channel '527b1c4 report.mem.mi.classweave_client/report.mem.mi.classweave_client.MainActivity (client)' consumer ~ consumed montion event,seq=15045
2026-03-26 16:54:04.686 20512-20512 DecorView[]             report.mem.mi.classweave_client      D  onWindowFocusChanged hasWindowFocus false
2026-03-26 16:54:05.318 20512-20512 NearbyConnections       report.mem.mi.classweave_client      D  Activity is hidden.
2026-03-26 16:54:05.318 20512-20512 NearbyConnections       report.mem.mi.classweave_client      D  Invalidating dispatch state.
2026-03-26 16:54:05.318 20512-20512 NearbyConnections       report.mem.mi.classweave_client      D  Stopping NFC dispatching.
2026-03-26 16:54:05.318 20512-20512 NearbyConnections       report.mem.mi.classweave_client      D  Can't stop NFC dispatching. Not dispatching.
2026-03-26 16:54:07.011 21703-21703 Zygote                  report.mem.mi.classweave_client      E  process_name_ptr:21703 report.mem.mi.classweave_client
2026-03-26 16:54:07.015 21703-21703 assweave_client         report.mem.mi.classweave_client      I  Late-enabling -Xcheck:jni
2026-03-26 16:54:07.039 21703-21703 System.err              report.mem.mi.classweave_client      W  android.system.ErrnoException: open failed: ENOENT (No such file or directory)
2026-03-26 16:54:07.039 21703-21703 System.err              report.mem.mi.classweave_client      W  	at libcore.io.Linux.open(Native Method)
2026-03-26 16:54:07.039 21703-21703 System.err              report.mem.mi.classweave_client      W  	at libcore.io.ForwardingOs.open(ForwardingOs.java:563)
2026-03-26 16:54:07.039 21703-21703 System.err              report.mem.mi.classweave_client      W  	at libcore.io.BlockGuardOs.open(BlockGuardOs.java:274)
2026-03-26 16:54:07.039 21703-21703 System.err              report.mem.mi.classweave_client      W  	at libcore.io.ForwardingOs.open(ForwardingOs.java:563)
2026-03-26 16:54:07.039 21703-21703 System.err              report.mem.mi.classweave_client      W  	at android.app.ActivityThread$AndroidOs.open(ActivityThread.java:8381)
2026-03-26 16:54:07.039 21703-21703 System.err              report.mem.mi.classweave_client      W  	at android.system.Os.open(Os.java:494)
2026-03-26 16:54:07.039 21703-21703 System.err              report.mem.mi.classweave_client      W  	at android.os.perfdebug.PerfDebugMonitorImpl.monitorVersionControl(PerfDebugMonitorImpl.java:206)
2026-03-26 16:54:07.039 21703-21703 System.err              report.mem.mi.classweave_client      W  	at android.os.perfdebug.PerfDebugMonitorImpl.prepareMonitor(PerfDebugMonitorImpl.java:187)
2026-03-26 16:54:07.039 21703-21703 System.err              report.mem.mi.classweave_client      W  	at android.app.ActivityThread.main(ActivityThread.java:8468)
2026-03-26 16:54:07.039 21703-21703 System.err              report.mem.mi.classweave_client      W  	at java.lang.reflect.Method.invoke(Native Method)
2026-03-26 16:54:07.039 21703-21703 System.err              report.mem.mi.classweave_client      W  	at com.android.internal.os.RuntimeInit$MethodAndArgsCaller.run(RuntimeInit.java:561)
2026-03-26 16:54:07.039 21703-21703 System.err              report.mem.mi.classweave_client      W  	at com.android.internal.os.ZygoteInit.main(ZygoteInit.java:954)
2026-03-26 16:54:07.040 21703-21703 MessageMonitor          report.mem.mi.classweave_client      I  Load libmiui_runtime
2026-03-26 16:54:07.052 21703-21703 Compatibil...geReporter report.mem.mi.classweave_client      D  Compat change id reported: 171979766; UID 10166; state: ENABLED
2026-03-26 16:54:07.060 21703-21719 AppScoutStateMachine    report.mem.mi.classweave_client      D  21703-ScoutStateMachinecreated
2026-03-26 16:54:07.061 21703-21703 ziparchive              report.mem.mi.classweave_client      W  Unable to open '/data/app/~~3xUUODQlXUTyGzlhUM_8Bg==/report.mem.mi.classweave_client-14nOx5plX28mTsBYGr2UnQ==/base.dm': No such file or directory
2026-03-26 16:54:07.061 21703-21703 ziparchive              report.mem.mi.classweave_client      W  Unable to open '/data/app/~~3xUUODQlXUTyGzlhUM_8Bg==/report.mem.mi.classweave_client-14nOx5plX28mTsBYGr2UnQ==/base.dm': No such file or directory
2026-03-26 16:54:07.160 21703-21703 Perf                    report.mem.mi.classweave_client      I  Connecting to perf service.
2026-03-26 16:54:07.164 21703-21703 GraphicsEnvironment     report.mem.mi.classweave_client      V  ANGLE Developer option for 'report.mem.mi.classweave_client' set to: 'default'
2026-03-26 16:54:07.164 21703-21703 GraphicsEnvironment     report.mem.mi.classweave_client      V  ANGLE GameManagerService for report.mem.mi.classweave_client: false
2026-03-26 16:54:07.164 21703-21703 GraphicsEnvironment     report.mem.mi.classweave_client      V  App is not on the allowlist for updatable production driver.
2026-03-26 16:54:07.166 21703-21703 ForceDarkHelperStubImpl report.mem.mi.classweave_client      I  initialize for report.mem.mi.classweave_client , ForceDarkOrigin
2026-03-26 16:54:07.167 21703-21703 assweave_client         report.mem.mi.classweave_client      D  JNI_OnLoad success
2026-03-26 16:54:07.167 21703-21703 MiuiForceDarkConfig     report.mem.mi.classweave_client      I  setConfig density:2.750000, mainRule:0, secondaryRule:0, tertiaryRule:0
2026-03-26 16:54:07.168 21703-21703 NetworkSecurityConfig   report.mem.mi.classweave_client      D  No Network Security Config specified, using platform default
2026-03-26 16:54:07.169 21703-21703 NetworkSecurityConfig   report.mem.mi.classweave_client      D  No Network Security Config specified, using platform default
2026-03-26 16:54:07.196 21703-21703 libc                    report.mem.mi.classweave_client      W  Access denied finding property "ro.vendor.df.effect.conflict"
2026-03-26 16:54:07.204 21703-21735 FlutterJNI              report.mem.mi.classweave_client      D  Beginning load of flutter...
2026-03-26 16:54:07.207 21703-21736 ResourceExtractor       report.mem.mi.classweave_client      I  Found extracted resources res_timestamp-1-1774515187404
2026-03-26 16:54:07.211 21703-21735 FlutterJNI              report.mem.mi.classweave_client      D  flutter (null) was loaded normally!
2026-03-26 16:54:07.225 21703-21734 ViewContentFactory      report.mem.mi.classweave_client      D  initViewContentFetcherClass
2026-03-26 16:54:07.225 21703-21734 ViewContentFactory      report.mem.mi.classweave_client      D  getInterceptorPackageInfo
2026-03-26 16:54:07.225 21703-21734 ViewContentFactory      report.mem.mi.classweave_client      D  getInitialApplication took 1ms
2026-03-26 16:54:07.225 21703-21734 ViewContentFactory      report.mem.mi.classweave_client      D  packageInfo.packageName: com.miui.catcherpatch
2026-03-26 16:54:07.226 21703-21703 assweave_client         report.mem.mi.classweave_client      W  Accessing hidden method Landroid/window/BackEvent;->getTouchX()F (blocked, linking, denied)
2026-03-26 16:54:07.226 21703-21703 assweave_client         report.mem.mi.classweave_client      W  Accessing hidden method Landroid/window/BackEvent;->getTouchY()F (blocked, linking, denied)
2026-03-26 16:54:07.226 21703-21703 assweave_client         report.mem.mi.classweave_client      W  Accessing hidden method Landroid/window/BackEvent;->getProgress()F (blocked, linking, denied)
2026-03-26 16:54:07.226 21703-21703 assweave_client         report.mem.mi.classweave_client      W  Accessing hidden method Landroid/window/BackEvent;->getSwipeEdge()I (blocked, linking, denied)
2026-03-26 16:54:07.226 21703-21703 assweave_client         report.mem.mi.classweave_client      W  Accessing hidden method Landroid/window/BackEvent;->getProgress()F (blocked, linking, denied)
2026-03-26 16:54:07.226 21703-21703 assweave_client         report.mem.mi.classweave_client      W  Accessing hidden method Landroid/window/BackEvent;->getSwipeEdge()I (blocked, linking, denied)
2026-03-26 16:54:07.234 21703-21734 ViewContentFactory      report.mem.mi.classweave_client      D  initViewContentFetcherClass took 9ms
2026-03-26 16:54:07.235 21703-21734 ContentCatcher          report.mem.mi.classweave_client      I  ViewContentFetcher : ViewContentFetcher
2026-03-26 16:54:07.235 21703-21734 ViewContentFactory      report.mem.mi.classweave_client      D  createInterceptor took 10ms
2026-03-26 16:54:07.236 21703-21734 ContentCatcherManager   report.mem.mi.classweave_client      E  failed to get ContentCatcherService.
2026-03-26 16:54:07.236 21703-21734 ContentCatcherManager   report.mem.mi.classweave_client      E  failed to get ContentCatcherService.
2026-03-26 16:54:07.242 21703-21738 vulkan                  report.mem.mi.classweave_client      D  searching for layers in '/data/app/~~3xUUODQlXUTyGzlhUM_8Bg==/report.mem.mi.classweave_client-14nOx5plX28mTsBYGr2UnQ==/lib/arm64'
2026-03-26 16:54:07.242 21703-21738 vulkan                  report.mem.mi.classweave_client      D  searching for layers in '/data/app/~~3xUUODQlXUTyGzlhUM_8Bg==/report.mem.mi.classweave_client-14nOx5plX28mTsBYGr2UnQ==/base.apk!/lib/arm64-v8a'
2026-03-26 16:54:07.248 21703-21738 vulkan                  report.mem.mi.classweave_client      D  added global layer 'VK_LAYER_KHRONOS_validation' from library '/data/app/~~3xUUODQlXUTyGzlhUM_8Bg==/report.mem.mi.classweave_client-14nOx5plX28mTsBYGr2UnQ==/base.apk!/lib/arm64-v8a/libVkLayer_khronos_validation.so'
2026-03-26 16:54:07.257 21703-21738 AdrenoVK-0              report.mem.mi.classweave_client      I  ===== BEGIN DUMP OF OVERRIDDEN SETTINGS =====
2026-03-26 16:54:07.257 21703-21738 AdrenoVK-0              report.mem.mi.classweave_client      I  ===== END DUMP OF OVERRIDDEN SETTINGS =====
2026-03-26 16:54:07.258 21703-21738 AdrenoVK-0              report.mem.mi.classweave_client      I  QUALCOMM build          : db3d445dbc, Ia06b22fa1a
                                                                                                    Build Date              : 10/04/21
                                                                                                    Shader Compiler Version : EV031.32.02.16
                                                                                                    Local Branch            : 
                                                                                                    Remote Branch           : 
                                                                                                    Remote Branch           : 
                                                                                                    Reconstruct Branch      : 
2026-03-26 16:54:07.258 21703-21738 AdrenoVK-0              report.mem.mi.classweave_client      I  Build Config            : S P 10.0.7 AArch64
2026-03-26 16:54:07.258 21703-21738 AdrenoVK-0              report.mem.mi.classweave_client      I  Driver Path             : /vendor/lib64/hw/vulkan.adreno.so
2026-03-26 16:54:07.263 21703-21738 flutter                 report.mem.mi.classweave_client      I  [IMPORTANT:flutter/shell/platform/android/android_context_vk_impeller.cc(62)] Using the Impeller rendering backend (Vulkan).
2026-03-26 16:54:07.264 21703-21738 AdrenoGLES-0            report.mem.mi.classweave_client      I  QUALCOMM build                   : db3d445dbc, Ia06b22fa1a
                                                                                                    Build Date                       : 10/04/21
                                                                                                    OpenGL ES Shader Compiler Version: EV031.32.02.16
                                                                                                    Local Branch                     : 
                                                                                                    Remote Branch                    : 
                                                                                                    Remote Branch                    : 
                                                                                                    Reconstruct Branch               : 
2026-03-26 16:54:07.264 21703-21738 AdrenoGLES-0            report.mem.mi.classweave_client      I  Build Config                     : S P 10.0.7 AArch64
2026-03-26 16:54:07.264 21703-21738 AdrenoGLES-0            report.mem.mi.classweave_client      I  Driver Path                      : /vendor/lib64/egl/libGLESv2_adreno.so
2026-03-26 16:54:07.266 21703-21738 AdrenoGLES-0            report.mem.mi.classweave_client      I  PFP: 0x016dd093, ME: 0x00000000
2026-03-26 16:54:07.275 21703-21738 libc                    report.mem.mi.classweave_client      W  Access denied finding property "vendor.migl.debug"
2026-03-26 16:54:07.278 21703-21738 flutter                 report.mem.mi.classweave_client      I  [IMPORTANT:flutter/shell/platform/android/android_context_gl_impeller.cc(104)] Using the Impeller rendering backend (OpenGLES).
2026-03-26 16:54:07.348 21703-21752 flutter                 report.mem.mi.classweave_client      I  The Dart VM service is listening on http://127.0.0.1:37505/9t4hfx2o6E4=/
2026-03-26 16:54:07.447 21703-21703 NearbyConnections       report.mem.mi.classweave_client      D  NfcDispatcher created.
2026-03-26 16:54:07.447 21703-21703 CW-Nearby               report.mem.mi.classweave_client      I  Plugin registered
2026-03-26 16:54:07.469 21703-21703 assweave_client         report.mem.mi.classweave_client      W  Accessing hidden method Landroid/view/accessibility/AccessibilityNodeInfo;->getSourceNodeId()J (unsupported,test-api, reflection, allowed)
2026-03-26 16:54:07.469 21703-21703 assweave_client         report.mem.mi.classweave_client      W  Accessing hidden method Landroid/view/accessibility/AccessibilityRecord;->getSourceNodeId()J (unsupported, reflection, allowed)
2026-03-26 16:54:07.469 21703-21703 assweave_client         report.mem.mi.classweave_client      W  Accessing hidden field Landroid/view/accessibility/AccessibilityNodeInfo;->mChildNodeIds:Landroid/util/LongArray; (unsupported, reflection, allowed)
2026-03-26 16:54:07.469 21703-21703 assweave_client         report.mem.mi.classweave_client      W  Accessing hidden method Landroid/util/LongArray;->get(I)J (unsupported, reflection, allowed)
2026-03-26 16:54:07.476 21703-21703 FlutterRenderer         report.mem.mi.classweave_client      D  Width is zero. 0,0
2026-03-26 16:54:07.478 21703-21703 IS_CTS_MODE             report.mem.mi.classweave_client      D  false
2026-03-26 16:54:07.478 21703-21703 MULTI_WINDOW_ENABLED    report.mem.mi.classweave_client      D  false
2026-03-26 16:54:07.479 21703-21703 DecorView[]             report.mem.mi.classweave_client      D  getWindowModeFromSystem  windowmode is 1
2026-03-26 16:54:07.483 21703-21703 NearbyConnections       report.mem.mi.classweave_client      D  Activity is visible.
2026-03-26 16:54:07.483 21703-21703 NearbyConnections       report.mem.mi.classweave_client      D  Invalidating dispatch state.
2026-03-26 16:54:07.483 21703-21703 NearbyConnections       report.mem.mi.classweave_client      D  Stopping NFC dispatching.
2026-03-26 16:54:07.483 21703-21703 NearbyConnections       report.mem.mi.classweave_client      D  Can't stop NFC dispatching. Not dispatching.
2026-03-26 16:54:07.498 21703-21703 DecorView[]             report.mem.mi.classweave_client      D  getWindowModeFromSystem  windowmode is 1
2026-03-26 16:54:07.498 21703-21703 DecorView[]             report.mem.mi.classweave_client      D  updateDecorCaptionStatus windowMode is 1
2026-03-26 16:54:07.960 21703-21703 flutter                 report.mem.mi.classweave_client      I  [Nearby-Dart] EventChannel listener attached
2026-03-26 16:54:08.130 21703-21703 Looper                  report.mem.mi.classweave_client      W  PerfMonitor looperActivity : package=report.mem.mi.classweave_client/.MainActivity time=1ms latency=1078ms running=0ms  procState=-1  historyMsgCount=4
2026-03-26 16:54:08.283 21703-21703 flutter                 report.mem.mi.classweave_client      I  [Nearby-Dart] startDiscovery
2026-03-26 16:54:08.289 21703-21703 flutter                 report.mem.mi.classweave_client      I  [Session] Transport state: TransportState.discovering (phase: SessionPhase.disconnected, wantConnect: false)
2026-03-26 16:54:08.290 21703-21703 FramePredict            report.mem.mi.classweave_client      D  FramePredict init: false
2026-03-26 16:54:08.290 21703-21703 Choreographer           report.mem.mi.classweave_client      I  Skipped 100 frames!  The application may be doing too much work on its main thread.
2026-03-26 16:54:08.327 21703-21703 FlutterRenderer         report.mem.mi.classweave_client      D  Width is zero. 0,0
2026-03-26 16:54:08.338 21703-21703 FlutterJNI              report.mem.mi.classweave_client      D  Sending viewport metrics to the engine.
2026-03-26 16:54:08.341 21703-21731 libEGL                  report.mem.mi.classweave_client      E  pre_cache appList: ,,,
2026-03-26 16:54:08.354 21703-21703 VRI[MainActivity]       report.mem.mi.classweave_client      D  vri.reportNextDraw android.view.ViewRootImpl.performTraversals:4013 android.view.ViewRootImpl.doTraversal:2725 android.view.ViewRootImpl$TraversalRunnable.run:9812 android.view.Choreographer$CallbackRecord.run:1505 android.view.Choreographer$CallbackRecord.run:1513 
2026-03-26 16:54:08.354 21703-21703 SurfaceView             report.mem.mi.classweave_client      D  UPDATE null, mIsCastMode = false
2026-03-26 16:54:08.357 21703-21738 libEGL                  report.mem.mi.classweave_client      E  pre_cache appList: ,,,
2026-03-26 16:54:08.414 21703-21703 Looper                  report.mem.mi.classweave_client      W  PerfMonitor doFrame : time=125ms vsyncFrame=0 latency=1112ms procState=-1 historyMsgCount=4
2026-03-26 16:54:08.495 21703-21738 libboost                report.mem.mi.classweave_client      E  fail to open node: No such file or directory
2026-03-26 16:54:08.520 21703-21703 CW-Nearby               report.mem.mi.classweave_client      I  EventChannel onListen — sink ready
2026-03-26 16:54:08.533 21703-21703 CW-Nearby               report.mem.mi.classweave_client      D  MethodChannel call: startDiscovery
2026-03-26 16:54:08.562 21703-21703 DecorView[]             report.mem.mi.classweave_client      D  getWindowModeFromSystem  windowmode is 1
2026-03-26 16:54:08.562 21703-21703 DecorView[]             report.mem.mi.classweave_client      D  updateDecorCaptionStatus windowMode is 1
2026-03-26 16:54:08.568 21703-21703 FlutterJNI              report.mem.mi.classweave_client      D  Sending viewport metrics to the engine.
2026-03-26 16:54:08.569 21703-21703 VRI[MainActivity]       report.mem.mi.classweave_client      D  vri.reportNextDraw android.view.ViewRootImpl.performTraversals:4013 android.view.ViewRootImpl.doTraversal:2725 android.view.ViewRootImpl$TraversalRunnable.run:9812 android.view.Choreographer$CallbackRecord.run:1505 android.view.Choreographer$CallbackRecord.run:1513 
2026-03-26 16:54:08.569 21703-21703 SurfaceView             report.mem.mi.classweave_client      D  UPDATE Surface(name=SurfaceView[report.mem.mi.classweave_client/report.mem.mi.classweave_client.MainActivity])/@0xabb8a8d, mIsProjectionMode = false
2026-03-26 16:54:08.570 21703-21703 VRI[MainActivity]       report.mem.mi.classweave_client      D  vri.Setup new sync id=0 syncSeqId=0
2026-03-26 16:54:08.572 21703-21731 assweave_client         report.mem.mi.classweave_client      D  MiuiProcessManagerServiceStub setSchedFifo
2026-03-26 16:54:08.572 21703-21731 MiuiProcessManagerImpl  report.mem.mi.classweave_client      I  setSchedFifo pid:21703, mode:3
2026-03-26 16:54:08.578 21703-21731 perf_hint               report.mem.mi.classweave_client      E  Session creation failed, mPreferredRateNanos: -1
2026-03-26 16:54:08.579 21703-21703 VRI[MainActivity]       report.mem.mi.classweave_client      D  vri.reportDrawFinished syncSeqId=0 android.view.ViewRootImpl.lambda$createSyncIfNeeded$4$android-view-ViewRootImpl:4081 android.view.ViewRootImpl$$ExternalSyntheticLambda2.run:6 android.os.Handler.handleCallback:942 android.os.Handler.dispatchMessage:99 android.os.Looper.loopOnce:211 
2026-03-26 16:54:08.587 21703-21703 NearbyConnections       report.mem.mi.classweave_client      D  NFC discovery stopped.
2026-03-26 16:54:08.587 21703-21703 NearbyConnections       report.mem.mi.classweave_client      D  Invalidating dispatch state.
2026-03-26 16:54:08.587 21703-21703 NearbyConnections       report.mem.mi.classweave_client      D  Stopping NFC dispatching.
2026-03-26 16:54:08.587 21703-21703 NearbyConnections       report.mem.mi.classweave_client      D  Can't stop NFC dispatching. Not dispatching.
2026-03-26 16:54:08.588 21703-21703 NearbyConnections       report.mem.mi.classweave_client      D  NFC discovery started.
2026-03-26 16:54:08.588 21703-21703 NearbyConnections       report.mem.mi.classweave_client      D  Invalidating dispatch state.
2026-03-26 16:54:08.588 21703-21703 NearbyConnections       report.mem.mi.classweave_client      D  Starting NFC dispatching.
2026-03-26 16:54:08.589 21703-21703 NearbyConnections       report.mem.mi.classweave_client      D  Cannot dispatch NFC events. NFC is not supported.
2026-03-26 16:54:08.589 21703-21703 CW-Nearby               report.mem.mi.classweave_client      I  Discovery started (service=com.classweave.bridge)
2026-03-26 16:54:08.594 21703-21703 DecorView[]             report.mem.mi.classweave_client      D  getWindowModeFromSystem  windowmode is 1
2026-03-26 16:54:08.594 21703-21703 DecorView[]             report.mem.mi.classweave_client      D  updateDecorCaptionStatus windowMode is 1
2026-03-26 16:54:08.599 21703-21703 FlutterJNI              report.mem.mi.classweave_client      D  Sending viewport metrics to the engine.
2026-03-26 16:54:08.608 21703-21703 FlutterJNI              report.mem.mi.classweave_client      D  Sending viewport metrics to the engine.
2026-03-26 16:54:08.610 21703-21703 DecorView[]             report.mem.mi.classweave_client      D  onWindowFocusChanged hasWindowFocus true
2026-03-26 16:54:08.610 21703-21703 HandWritingStubImpl     report.mem.mi.classweave_client      I  refreshLastKeyboardType: 1
2026-03-26 16:54:08.610 21703-21703 HandWritingStubImpl     report.mem.mi.classweave_client      I  getCurrentKeyboardType: 1
2026-03-26 16:54:08.624 21703-21703 HandWritingStubImpl     report.mem.mi.classweave_client      I  getCurrentKeyboardType: 1
2026-03-26 16:54:14.287 21703-21980 ProfileInstaller        report.mem.mi.classweave_client      D  Installing profile for report.mem.mi.classweave_client
2026-03-26 16:54:32.547 21703-21715 assweave_client         report.mem.mi.classweave_client      I  This is non sticky GC, maxfree is 8388608 minfree is 2097152
2026-03-26 16:54:37.088 21703-21703 NearbyConnections       report.mem.mi.classweave_client      D  Activity is hidden.
2026-03-26 16:54:37.088 21703-21703 NearbyConnections       report.mem.mi.classweave_client      D  Invalidating dispatch state.
2026-03-26 16:54:37.088 21703-21703 NearbyConnections       report.mem.mi.classweave_client      D  Stopping NFC dispatching.
2026-03-26 16:54:37.088 21703-21703 NearbyConnections       report.mem.mi.classweave_client      D  Can't stop NFC dispatching. Not dispatching.
2026-03-26 16:54:37.108 21703-21703 DecorView[]             report.mem.mi.classweave_client      D  onWindowFocusChanged hasWindowFocus false
2026-03-26 16:54:37.118 21703-21703 MiuiMagicP...ubHeadImpl report.mem.mi.classweave_client      W  MiuiMagicPointerUtilsStubHeadImpl has been initialized !!
2026-03-26 16:54:40.195 21703-21703 NearbyConnections       report.mem.mi.classweave_client      D  Activity is visible.
2026-03-26 16:54:40.195 21703-21703 NearbyConnections       report.mem.mi.classweave_client      D  Invalidating dispatch state.
2026-03-26 16:54:40.195 21703-21703 NearbyConnections       report.mem.mi.classweave_client      D  Starting NFC dispatching.
2026-03-26 16:54:40.196 21703-21703 NearbyConnections       report.mem.mi.classweave_client      D  Cannot dispatch NFC events. NFC is not supported.
2026-03-26 16:54:40.200 21703-21719 AppScoutStateMachine    report.mem.mi.classweave_client      D  21703-ScoutStateMachinecreated
2026-03-26 16:54:40.232 21703-21703 FlutterJNI              report.mem.mi.classweave_client      D  Sending viewport metrics to the engine.
2026-03-26 16:54:40.236 21703-21703 VRI[MainActivity]       report.mem.mi.classweave_client      D  vri.reportNextDraw android.view.ViewRootImpl.performTraversals:4013 android.view.ViewRootImpl.doTraversal:2725 android.view.ViewRootImpl$TraversalRunnable.run:9812 android.view.Choreographer$CallbackRecord.run:1505 android.view.Choreographer$CallbackRecord.run:1513 
2026-03-26 16:54:40.236 21703-21703 SurfaceView             report.mem.mi.classweave_client      D  UPDATE Surface(name=SurfaceView[report.mem.mi.classweave_client/report.mem.mi.classweave_client.MainActivity])/@0x88afd4a, mIsProjectionMode = false
2026-03-26 16:54:40.237 21703-21703 VRI[MainActivity]       report.mem.mi.classweave_client      D  vri.Setup new sync id=1 syncSeqId=0
2026-03-26 16:54:40.258 21703-21703 VRI[MainActivity]       report.mem.mi.classweave_client      D  vri.reportDrawFinished syncSeqId=0 android.view.ViewRootImpl.lambda$createSyncIfNeeded$4$android-view-ViewRootImpl:4081 android.view.ViewRootImpl$$ExternalSyntheticLambda2.run:6 android.os.Handler.handleCallback:942 android.os.Handler.dispatchMessage:99 android.os.Looper.loopOnce:211 
2026-03-26 16:54:40.323 21703-21703 DecorView[]             report.mem.mi.classweave_client      D  onWindowFocusChanged hasWindowFocus true
2026-03-26 16:54:40.323 21703-21703 HandWritingStubImpl     report.mem.mi.classweave_client      I  refreshLastKeyboardType: 1
2026-03-26 16:54:40.323 21703-21703 HandWritingStubImpl     report.mem.mi.classweave_client      I  getCurrentKeyboardType: 1
2026-03-26 16:55:10.389 21703-21703 DecorView[]             report.mem.mi.classweave_client      D  onWindowFocusChanged hasWindowFocus false
2026-03-26 16:55:10.405 21703-21703 NearbyConnections       report.mem.mi.classweave_client      D  Activity is hidden.
2026-03-26 16:55:10.406 21703-21703 NearbyConnections       report.mem.mi.classweave_client      D  Invalidating dispatch state.
2026-03-26 16:55:10.406 21703-21703 NearbyConnections       report.mem.mi.classweave_client      D  Stopping NFC dispatching.
2026-03-26 16:55:10.406 21703-21703 NearbyConnections       report.mem.mi.classweave_client      D  Can't stop NFC dispatching. Not dispatching.
2026-03-26 16:55:10.423 21703-21703 FlutterJNI              report.mem.mi.classweave_client      D  Sending viewport metrics to the engine.
2026-03-26 16:55:36.729 21703-21703 NearbyConnections       report.mem.mi.classweave_client      D  Activity is visible.
2026-03-26 16:55:36.729 21703-21703 NearbyConnections       report.mem.mi.classweave_client      D  Invalidating dispatch state.
2026-03-26 16:55:36.729 21703-21703 NearbyConnections       report.mem.mi.classweave_client      D  Starting NFC dispatching.
2026-03-26 16:55:36.730 21703-21703 NearbyConnections       report.mem.mi.classweave_client      D  Cannot dispatch NFC events. NFC is not supported.
2026-03-26 16:55:36.736 21703-21719 AppScoutStateMachine    report.mem.mi.classweave_client      D  21703-ScoutStateMachinecreated
2026-03-26 16:55:36.778 21703-21703 FlutterJNI              report.mem.mi.classweave_client      D  Sending viewport metrics to the engine.
2026-03-26 16:55:36.787 21703-21703 VRI[MainActivity]       report.mem.mi.classweave_client      D  vri.reportNextDraw android.view.ViewRootImpl.performTraversals:4013 android.view.ViewRootImpl.doTraversal:2725 android.view.ViewRootImpl$TraversalRunnable.run:9812 android.view.Choreographer$CallbackRecord.run:1505 android.view.Choreographer$CallbackRecord.run:1513 
2026-03-26 16:55:36.787 21703-21703 SurfaceView             report.mem.mi.classweave_client      D  UPDATE Surface(name=SurfaceView[report.mem.mi.classweave_client/report.mem.mi.classweave_client.MainActivity])/@0xb628325, mIsProjectionMode = false
2026-03-26 16:55:36.791 21703-21703 VRI[MainActivity]       report.mem.mi.classweave_client      D  vri.Setup new sync id=2 syncSeqId=0
2026-03-26 16:55:36.817 21703-21703 VRI[MainActivity]       report.mem.mi.classweave_client      D  vri.reportDrawFinished syncSeqId=0 android.view.ViewRootImpl.lambda$createSyncIfNeeded$4$android-view-ViewRootImpl:4081 android.view.ViewRootImpl$$ExternalSyntheticLambda2.run:6 android.os.Handler.handleCallback:942 android.os.Handler.dispatchMessage:99 android.os.Looper.loopOnce:211 
2026-03-26 16:55:36.837 21703-21703 DecorView[]             report.mem.mi.classweave_client      D  onWindowFocusChanged hasWindowFocus true
2026-03-26 16:55:36.837 21703-21703 HandWritingStubImpl     report.mem.mi.classweave_client      I  refreshLastKeyboardType: 1
2026-03-26 16:55:36.837 21703-21703 HandWritingStubImpl     report.mem.mi.classweave_client      I  getCurrentKeyboardType: 1
2026-03-26 16:56:58.781 21703-21703 FlutterJNI              report.mem.mi.classweave_client      D  Sending viewport metrics to the engine.
2026-03-26 16:56:58.787 21703-21703 NearbyConnections       report.mem.mi.classweave_client      D  Activity is hidden.
2026-03-26 16:56:58.787 21703-21703 NearbyConnections       report.mem.mi.classweave_client      D  Invalidating dispatch state.
2026-03-26 16:56:58.787 21703-21703 NearbyConnections       report.mem.mi.classweave_client      D  Stopping NFC dispatching.
2026-03-26 16:56:58.787 21703-21703 NearbyConnections       report.mem.mi.classweave_client      D  Can't stop NFC dispatching. Not dispatching.
2026-03-26 16:56:58.796 21703-21703 DecorView[]             report.mem.mi.classweave_client      D  onWindowFocusChanged hasWindowFocus false
2026-03-26 17:01:01.652 21703-21703 NearbyConnections       report.mem.mi.classweave_client      D  Activity is visible.
2026-03-26 17:01:01.652 21703-21703 NearbyConnections       report.mem.mi.classweave_client      D  Invalidating dispatch state.
2026-03-26 17:01:01.652 21703-21703 NearbyConnections       report.mem.mi.classweave_client      D  Starting NFC dispatching.
2026-03-26 17:01:01.654 21703-21703 NearbyConnections       report.mem.mi.classweave_client      D  Cannot dispatch NFC events. NFC is not supported.
2026-03-26 17:01:01.674 21703-21724 AppScoutStateMachine    report.mem.mi.classweave_client      D  21703-ScoutStateMachinecreated
2026-03-26 17:01:01.700 21703-21703 FlutterJNI              report.mem.mi.classweave_client      D  Sending viewport metrics to the engine.
2026-03-26 17:01:01.863 21703-21703 VRI[MainActivity]       report.mem.mi.classweave_client      D  vri.reportNextDraw android.view.ViewRootImpl.performTraversals:4013 android.view.ViewRootImpl.doTraversal:2725 android.view.ViewRootImpl$TraversalRunnable.run:9812 android.view.Choreographer$CallbackRecord.run:1505 android.view.Choreographer$CallbackRecord.run:1513 
2026-03-26 17:01:01.864 21703-21703 SurfaceView             report.mem.mi.classweave_client      D  UPDATE Surface(name=SurfaceView[report.mem.mi.classweave_client/report.mem.mi.classweave_client.MainActivity])/@0xbd3c34c, mIsProjectionMode = false
2026-03-26 17:01:01.865 21703-21703 VRI[MainActivity]       report.mem.mi.classweave_client      D  vri.Setup new sync id=3 syncSeqId=0
2026-03-26 17:01:01.883 21703-21703 VRI[MainActivity]       report.mem.mi.classweave_client      D  vri.reportNextDraw android.view.ViewRootImpl.handleResized:2083 android.view.ViewRootImpl.-$$Nest$mhandleResized:0 android.view.ViewRootImpl$ViewRootHandler.handleMessageImpl:6167 android.view.ViewRootImpl$ViewRootHandler.handleMessage:6136 android.os.Handler.dispatchMessage:106 
2026-03-26 17:01:01.941 21703-21703 FlutterJNI              report.mem.mi.classweave_client      D  Sending viewport metrics to the engine.
2026-03-26 17:01:01.943 21703-21703 VRI[MainActivity]       report.mem.mi.classweave_client      D  vri.Setup new sync id=4 syncSeqId=0
2026-03-26 17:01:01.981 21703-21703 VRI[MainActivity]       report.mem.mi.classweave_client      D  vri.reportDrawFinished syncSeqId=0 android.view.ViewRootImpl.lambda$createSyncIfNeeded$4$android-view-ViewRootImpl:4081 android.view.ViewRootImpl$$ExternalSyntheticLambda2.run:6 android.os.Handler.handleCallback:942 android.os.Handler.dispatchMessage:99 android.os.Looper.loopOnce:211 
2026-03-26 17:01:01.982 21703-21703 VRI[MainActivity]       report.mem.mi.classweave_client      D  vri.reportDrawFinished syncSeqId=0 android.view.ViewRootImpl.lambda$createSyncIfNeeded$4$android-view-ViewRootImpl:4081 android.view.ViewRootImpl$$ExternalSyntheticLambda2.run:6 android.os.Handler.handleCallback:942 android.os.Handler.dispatchMessage:99 android.os.Looper.loopOnce:211 
2026-03-26 17:01:03.923 21703-21703 InsetsControllerImpl    report.mem.mi.classweave_client      I  change fadeInDuration from 500ms to 750ms for the lowmem and middle device
2026-03-26 17:01:03.951 21703-21703 FlutterJNI              report.mem.mi.classweave_client      D  Sending viewport metrics to the engine.
2026-03-26 17:01:03.959 21703-21703 DecorView[]             report.mem.mi.classweave_client      D  onWindowFocusChanged hasWindowFocus true
2026-03-26 17:01:03.960 21703-21703 HandWritingStubImpl     report.mem.mi.classweave_client      I  refreshLastKeyboardType: 1
2026-03-26 17:01:03.960 21703-21703 HandWritingStubImpl     report.mem.mi.classweave_client      I  getCurrentKeyboardType: 1
2026-03-26 17:01:04.014 21703-21714 assweave_client         report.mem.mi.classweave_client      I  Compiler allocated 4964KB to compile void android.view.ViewRootImpl.performTraversals()
2026-03-26 17:01:25.639 23512-23512 Zygote                  report.mem.mi.classweave_client      E  process_name_ptr:23512 report.mem.mi.classweave_client
2026-03-26 17:01:25.646 23512-23512 assweave_client         report.mem.mi.classweave_client      I  Late-enabling -Xcheck:jni
2026-03-26 17:01:25.694 23512-23512 System.err              report.mem.mi.classweave_client      W  android.system.ErrnoException: open failed: ENOENT (No such file or directory)
2026-03-26 17:01:25.695 23512-23512 System.err              report.mem.mi.classweave_client      W  	at libcore.io.Linux.open(Native Method)
2026-03-26 17:01:25.695 23512-23512 System.err              report.mem.mi.classweave_client      W  	at libcore.io.ForwardingOs.open(ForwardingOs.java:563)
2026-03-26 17:01:25.695 23512-23512 System.err              report.mem.mi.classweave_client      W  	at libcore.io.BlockGuardOs.open(BlockGuardOs.java:274)
2026-03-26 17:01:25.695 23512-23512 System.err              report.mem.mi.classweave_client      W  	at libcore.io.ForwardingOs.open(ForwardingOs.java:563)
2026-03-26 17:01:25.695 23512-23512 System.err              report.mem.mi.classweave_client      W  	at android.app.ActivityThread$AndroidOs.open(ActivityThread.java:8381)
2026-03-26 17:01:25.695 23512-23512 System.err              report.mem.mi.classweave_client      W  	at android.system.Os.open(Os.java:494)
2026-03-26 17:01:25.695 23512-23512 System.err              report.mem.mi.classweave_client      W  	at android.os.perfdebug.PerfDebugMonitorImpl.monitorVersionControl(PerfDebugMonitorImpl.java:206)
2026-03-26 17:01:25.695 23512-23512 System.err              report.mem.mi.classweave_client      W  	at android.os.perfdebug.PerfDebugMonitorImpl.prepareMonitor(PerfDebugMonitorImpl.java:187)
2026-03-26 17:01:25.695 23512-23512 System.err              report.mem.mi.classweave_client      W  	at android.app.ActivityThread.main(ActivityThread.java:8468)
2026-03-26 17:01:25.695 23512-23512 System.err              report.mem.mi.classweave_client      W  	at java.lang.reflect.Method.invoke(Native Method)
2026-03-26 17:01:25.695 23512-23512 System.err              report.mem.mi.classweave_client      W  	at com.android.internal.os.RuntimeInit$MethodAndArgsCaller.run(RuntimeInit.java:561)
2026-03-26 17:01:25.695 23512-23512 System.err              report.mem.mi.classweave_client      W  	at com.android.internal.os.ZygoteInit.main(ZygoteInit.java:954)
2026-03-26 17:01:25.695 23512-23512 MessageMonitor          report.mem.mi.classweave_client      I  Load libmiui_runtime
2026-03-26 17:01:25.711 23512-23528 AppScoutStateMachine    report.mem.mi.classweave_client      D  23512-ScoutStateMachinecreated
2026-03-26 17:01:25.722 23512-23512 assweave_client         report.mem.mi.classweave_client      W  DexFile /data/data/report.mem.mi.classweave_client/code_cache/.studio/instruments-2fd5708c.jar is in boot class path but is not in a known location
2026-03-26 17:01:25.729 23512-23512 assweave_client         report.mem.mi.classweave_client      W  Redefining intrinsic method java.lang.Thread java.lang.Thread.currentThread(). This may cause the unexpected use of the original definition of java.lang.Thread java.lang.Thread.currentThread()in methods that have already been compiled.
2026-03-26 17:01:25.729 23512-23512 assweave_client         report.mem.mi.classweave_client      W  Redefining intrinsic method boolean java.lang.Thread.interrupted(). This may cause the unexpected use of the original definition of boolean java.lang.Thread.interrupted()in methods that have already been compiled.
2026-03-26 17:01:25.737 23512-23512 Compatibil...geReporter report.mem.mi.classweave_client      D  Compat change id reported: 171979766; UID 10166; state: ENABLED
2026-03-26 17:01:25.747 23512-23512 ziparchive              report.mem.mi.classweave_client      W  Unable to open '/data/data/report.mem.mi.classweave_client/code_cache/.overlay/base.apk/classes8.dm': No such file or directory
2026-03-26 17:01:25.747 23512-23512 ziparchive              report.mem.mi.classweave_client      W  Unable to open '/data/app/~~3xUUODQlXUTyGzlhUM_8Bg==/report.mem.mi.classweave_client-14nOx5plX28mTsBYGr2UnQ==/base.dm': No such file or directory
2026-03-26 17:01:25.747 23512-23512 ziparchive              report.mem.mi.classweave_client      W  Unable to open '/data/app/~~3xUUODQlXUTyGzlhUM_8Bg==/report.mem.mi.classweave_client-14nOx5plX28mTsBYGr2UnQ==/base.dm': No such file or directory
2026-03-26 17:01:25.846 23512-23512 Perf                    report.mem.mi.classweave_client      I  Connecting to perf service.
2026-03-26 17:01:25.849 23512-23512 GraphicsEnvironment     report.mem.mi.classweave_client      V  ANGLE Developer option for 'report.mem.mi.classweave_client' set to: 'default'
2026-03-26 17:01:25.849 23512-23512 GraphicsEnvironment     report.mem.mi.classweave_client      V  ANGLE GameManagerService for report.mem.mi.classweave_client: false
2026-03-26 17:01:25.850 23512-23512 GraphicsEnvironment     report.mem.mi.classweave_client      V  App is not on the allowlist for updatable production driver.
2026-03-26 17:01:25.852 23512-23512 ForceDarkHelperStubImpl report.mem.mi.classweave_client      I  initialize for report.mem.mi.classweave_client , ForceDarkOrigin
2026-03-26 17:01:25.852 23512-23512 assweave_client         report.mem.mi.classweave_client      D  JNI_OnLoad success
2026-03-26 17:01:25.853 23512-23512 MiuiForceDarkConfig     report.mem.mi.classweave_client      I  setConfig density:2.750000, mainRule:0, secondaryRule:0, tertiaryRule:0
2026-03-26 17:01:25.856 23512-23512 NetworkSecurityConfig   report.mem.mi.classweave_client      D  No Network Security Config specified, using platform default
2026-03-26 17:01:25.856 23512-23512 NetworkSecurityConfig   report.mem.mi.classweave_client      D  No Network Security Config specified, using platform default
2026-03-26 17:01:25.883 23512-23512 libc                    report.mem.mi.classweave_client      W  Access denied finding property "ro.vendor.df.effect.conflict"
2026-03-26 17:01:25.892 23512-23543 ResourceExtractor       report.mem.mi.classweave_client      I  Found extracted resources res_timestamp-1-1774515187404
2026-03-26 17:01:25.892 23512-23542 FlutterJNI              report.mem.mi.classweave_client      D  Beginning load of flutter...
2026-03-26 17:01:25.901 23512-23542 FlutterJNI              report.mem.mi.classweave_client      D  flutter (null) was loaded normally!
2026-03-26 17:01:25.914 23512-23541 ViewContentFactory      report.mem.mi.classweave_client      D  initViewContentFetcherClass
2026-03-26 17:01:25.914 23512-23541 ViewContentFactory      report.mem.mi.classweave_client      D  getInterceptorPackageInfo
2026-03-26 17:01:25.914 23512-23541 ViewContentFactory      report.mem.mi.classweave_client      D  getInitialApplication took 1ms
2026-03-26 17:01:25.914 23512-23541 ViewContentFactory      report.mem.mi.classweave_client      D  packageInfo.packageName: com.miui.catcherpatch
2026-03-26 17:01:25.917 23512-23512 assweave_client         report.mem.mi.classweave_client      W  Accessing hidden method Landroid/window/BackEvent;->getTouchX()F (blocked, linking, denied)
2026-03-26 17:01:25.917 23512-23512 assweave_client         report.mem.mi.classweave_client      W  Accessing hidden method Landroid/window/BackEvent;->getTouchY()F (blocked, linking, denied)
2026-03-26 17:01:25.917 23512-23512 assweave_client         report.mem.mi.classweave_client      W  Accessing hidden method Landroid/window/BackEvent;->getProgress()F (blocked, linking, denied)
2026-03-26 17:01:25.917 23512-23512 assweave_client         report.mem.mi.classweave_client      W  Accessing hidden method Landroid/window/BackEvent;->getSwipeEdge()I (blocked, linking, denied)
2026-03-26 17:01:25.918 23512-23512 assweave_client         report.mem.mi.classweave_client      W  Accessing hidden method Landroid/window/BackEvent;->getProgress()F (blocked, linking, denied)
2026-03-26 17:01:25.918 23512-23512 assweave_client         report.mem.mi.classweave_client      W  Accessing hidden method Landroid/window/BackEvent;->getSwipeEdge()I (blocked, linking, denied)
2026-03-26 17:01:25.920 23512-23541 ViewContentFactory      report.mem.mi.classweave_client      D  initViewContentFetcherClass took 7ms
2026-03-26 17:01:25.920 23512-23541 ContentCatcher          report.mem.mi.classweave_client      I  ViewContentFetcher : ViewContentFetcher
2026-03-26 17:01:25.920 23512-23541 ViewContentFactory      report.mem.mi.classweave_client      D  createInterceptor took 7ms
2026-03-26 17:01:25.922 23512-23541 ContentCatcherManager   report.mem.mi.classweave_client      E  failed to get ContentCatcherService.
2026-03-26 17:01:25.922 23512-23541 ContentCatcherManager   report.mem.mi.classweave_client      E  failed to get ContentCatcherService.
2026-03-26 17:01:25.941 23512-23545 vulkan                  report.mem.mi.classweave_client      D  searching for layers in '/data/app/~~3xUUODQlXUTyGzlhUM_8Bg==/report.mem.mi.classweave_client-14nOx5plX28mTsBYGr2UnQ==/lib/arm64'
2026-03-26 17:01:25.941 23512-23545 vulkan                  report.mem.mi.classweave_client      D  searching for layers in '/data/app/~~3xUUODQlXUTyGzlhUM_8Bg==/report.mem.mi.classweave_client-14nOx5plX28mTsBYGr2UnQ==/base.apk!/lib/arm64-v8a'
2026-03-26 17:01:25.944 23512-23545 vulkan                  report.mem.mi.classweave_client      D  added global layer 'VK_LAYER_KHRONOS_validation' from library '/data/app/~~3xUUODQlXUTyGzlhUM_8Bg==/report.mem.mi.classweave_client-14nOx5plX28mTsBYGr2UnQ==/base.apk!/lib/arm64-v8a/libVkLayer_khronos_validation.so'
2026-03-26 17:01:25.955 23512-23545 AdrenoVK-0              report.mem.mi.classweave_client      I  ===== BEGIN DUMP OF OVERRIDDEN SETTINGS =====
2026-03-26 17:01:25.955 23512-23545 AdrenoVK-0              report.mem.mi.classweave_client      I  ===== END DUMP OF OVERRIDDEN SETTINGS =====
2026-03-26 17:01:25.956 23512-23545 AdrenoVK-0              report.mem.mi.classweave_client      I  QUALCOMM build          : db3d445dbc, Ia06b22fa1a
                                                                                                    Build Date              : 10/04/21
                                                                                                    Shader Compiler Version : EV031.32.02.16
                                                                                                    Local Branch            : 
                                                                                                    Remote Branch           : 
                                                                                                    Remote Branch           : 
                                                                                                    Reconstruct Branch      : 
2026-03-26 17:01:25.956 23512-23545 AdrenoVK-0              report.mem.mi.classweave_client      I  Build Config            : S P 10.0.7 AArch64
2026-03-26 17:01:25.956 23512-23545 AdrenoVK-0              report.mem.mi.classweave_client      I  Driver Path             : /vendor/lib64/hw/vulkan.adreno.so
2026-03-26 17:01:25.960 23512-23545 flutter                 report.mem.mi.classweave_client      I  [IMPORTANT:flutter/shell/platform/android/android_context_vk_impeller.cc(62)] Using the Impeller rendering backend (Vulkan).
2026-03-26 17:01:25.961 23512-23545 AdrenoGLES-0            report.mem.mi.classweave_client      I  QUALCOMM build                   : db3d445dbc, Ia06b22fa1a
                                                                                                    Build Date                       : 10/04/21
                                                                                                    OpenGL ES Shader Compiler Version: EV031.32.02.16
                                                                                                    Local Branch                     : 
                                                                                                    Remote Branch                    : 
                                                                                                    Remote Branch                    : 
                                                                                                    Reconstruct Branch               : 
2026-03-26 17:01:25.961 23512-23545 AdrenoGLES-0            report.mem.mi.classweave_client      I  Build Config                     : S P 10.0.7 AArch64
2026-03-26 17:01:25.961 23512-23545 AdrenoGLES-0            report.mem.mi.classweave_client      I  Driver Path                      : /vendor/lib64/egl/libGLESv2_adreno.so
2026-03-26 17:01:25.964 23512-23545 AdrenoGLES-0            report.mem.mi.classweave_client      I  PFP: 0x016dd093, ME: 0x00000000
2026-03-26 17:01:25.971 23512-23545 libc                    report.mem.mi.classweave_client      W  Access denied finding property "vendor.migl.debug"
2026-03-26 17:01:25.974 23512-23545 flutter                 report.mem.mi.classweave_client      I  [IMPORTANT:flutter/shell/platform/android/android_context_gl_impeller.cc(104)] Using the Impeller rendering backend (OpenGLES).
2026-03-26 17:01:26.034 23512-23558 flutter                 report.mem.mi.classweave_client      I  The Dart VM service is listening on http://127.0.0.1:39351/YZ5j1GSLY9k=/
2026-03-26 17:01:26.207 23512-23512 NearbyConnections       report.mem.mi.classweave_client      D  NfcDispatcher created.
2026-03-26 17:01:26.207 23512-23512 CW-Nearby               report.mem.mi.classweave_client      I  Plugin registered
2026-03-26 17:01:26.230 23512-23512 assweave_client         report.mem.mi.classweave_client      W  Accessing hidden method Landroid/view/accessibility/AccessibilityNodeInfo;->getSourceNodeId()J (unsupported,test-api, reflection, allowed)
2026-03-26 17:01:26.230 23512-23512 assweave_client         report.mem.mi.classweave_client      W  Accessing hidden method Landroid/view/accessibility/AccessibilityRecord;->getSourceNodeId()J (unsupported, reflection, allowed)
2026-03-26 17:01:26.230 23512-23512 assweave_client         report.mem.mi.classweave_client      W  Accessing hidden field Landroid/view/accessibility/AccessibilityNodeInfo;->mChildNodeIds:Landroid/util/LongArray; (unsupported, reflection, allowed)
2026-03-26 17:01:26.230 23512-23512 assweave_client         report.mem.mi.classweave_client      W  Accessing hidden method Landroid/util/LongArray;->get(I)J (unsupported, reflection, allowed)
2026-03-26 17:01:26.238 23512-23512 FlutterRenderer         report.mem.mi.classweave_client      D  Width is zero. 0,0
2026-03-26 17:01:26.240 23512-23512 IS_CTS_MODE             report.mem.mi.classweave_client      D  false
2026-03-26 17:01:26.240 23512-23512 MULTI_WINDOW_ENABLED    report.mem.mi.classweave_client      D  false
2026-03-26 17:01:26.241 23512-23512 DecorView[]             report.mem.mi.classweave_client      D  getWindowModeFromSystem  windowmode is 1
2026-03-26 17:01:26.245 23512-23512 NearbyConnections       report.mem.mi.classweave_client      D  Activity is visible.
2026-03-26 17:01:26.245 23512-23512 NearbyConnections       report.mem.mi.classweave_client      D  Invalidating dispatch state.
2026-03-26 17:01:26.245 23512-23512 NearbyConnections       report.mem.mi.classweave_client      D  Stopping NFC dispatching.
2026-03-26 17:01:26.245 23512-23512 NearbyConnections       report.mem.mi.classweave_client      D  Can't stop NFC dispatching. Not dispatching.
2026-03-26 17:01:26.259 23512-23512 DecorView[]             report.mem.mi.classweave_client      D  getWindowModeFromSystem  windowmode is 1
2026-03-26 17:01:26.259 23512-23512 DecorView[]             report.mem.mi.classweave_client      D  updateDecorCaptionStatus windowMode is 1
2026-03-26 17:01:26.691 23512-23512 flutter                 report.mem.mi.classweave_client      I  [Nearby-Dart] EventChannel listener attached
2026-03-26 17:01:26.849 23512-23512 Looper                  report.mem.mi.classweave_client      W  PerfMonitor looperActivity : package=report.mem.mi.classweave_client/.MainActivity time=1ms latency=1139ms running=0ms  procState=-1  historyMsgCount=4
2026-03-26 17:01:26.990 23512-23512 flutter                 report.mem.mi.classweave_client      I  [Nearby-Dart] startDiscovery
2026-03-26 17:01:26.996 23512-23512 flutter                 report.mem.mi.classweave_client      I  [Session] Transport state: TransportState.discovering (phase: SessionPhase.disconnected, wantConnect: false)
2026-03-26 17:01:27.022 23512-23512 FramePredict            report.mem.mi.classweave_client      D  FramePredict init: false
2026-03-26 17:01:27.022 23512-23512 Choreographer           report.mem.mi.classweave_client      I  Skipped 103 frames!  The application may be doing too much work on its main thread.
2026-03-26 17:01:27.054 23512-23512 FlutterRenderer         report.mem.mi.classweave_client      D  Width is zero. 0,0
2026-03-26 17:01:27.065 23512-23512 FlutterJNI              report.mem.mi.classweave_client      D  Sending viewport metrics to the engine.
2026-03-26 17:01:27.067 23512-23538 libEGL                  report.mem.mi.classweave_client      E  pre_cache appList: ,,,
2026-03-26 17:01:27.068 23512-23512 VRI[MainActivity]       report.mem.mi.classweave_client      D  vri.reportNextDraw android.view.ViewRootImpl.performTraversals:4013 android.view.ViewRootImpl.doTraversal:2725 android.view.ViewRootImpl$TraversalRunnable.run:9812 android.view.Choreographer$CallbackRecord.run:1505 android.view.Choreographer$CallbackRecord.run:1513 
2026-03-26 17:01:27.068 23512-23512 SurfaceView             report.mem.mi.classweave_client      D  UPDATE null, mIsCastMode = false
2026-03-26 17:01:27.072 23512-23545 libEGL                  report.mem.mi.classweave_client      E  pre_cache appList: ,,,
2026-03-26 17:01:27.125 23512-23512 Looper                  report.mem.mi.classweave_client      W  PerfMonitor doFrame : time=103ms vsyncFrame=0 latency=1152ms procState=-1 historyMsgCount=5
2026-03-26 17:01:27.182 23512-23545 libboost                report.mem.mi.classweave_client      E  fail to open node: No such file or directory
2026-03-26 17:01:27.202 23512-23533 assweave_client         report.mem.mi.classweave_client      I  ProcessProfilingInfo new_methods=0 is saved saved_to_disk=0 resolve_classes_delay=8000
2026-03-26 17:01:27.211 23512-23512 CW-Nearby               report.mem.mi.classweave_client      I  EventChannel onListen — sink ready
2026-03-26 17:01:27.224 23512-23512 CW-Nearby               report.mem.mi.classweave_client      D  MethodChannel call: startDiscovery
2026-03-26 17:01:27.224 23512-23512 CW-Nearby               report.mem.mi.classweave_client      I  startDiscovery() called
2026-03-26 17:01:27.225 23512-23512 CW-Nearby               report.mem.mi.classweave_client      I  All permissions granted, proceeding to doStartDiscovery
2026-03-26 17:01:27.227 23512-23512 CW-Nearby               report.mem.mi.classweave_client      I  doStartDiscovery: SERVICE_ID=com.classweave.bridge, strategy=P2P_STAR
2026-03-26 17:01:27.237 23512-23512 CW-Nearby               report.mem.mi.classweave_client      I  Permission state (API 33):
                                                                                                      ACCESS_FINE_LOCATION = GRANTED
                                                                                                      ACCESS_COARSE_LOCATION = GRANTED
                                                                                                      BLUETOOTH_ADVERTISE = GRANTED
                                                                                                      BLUETOOTH_CONNECT = GRANTED
                                                                                                      BLUETOOTH_SCAN = GRANTED
                                                                                                      NEARBY_WIFI_DEVICES = GRANTED
                                                                                                      BT_ENABLED = true
                                                                                                      LOCATION_ENABLED = true
2026-03-26 17:01:27.256 23512-23512 DecorView[]             report.mem.mi.classweave_client      D  getWindowModeFromSystem  windowmode is 1
2026-03-26 17:01:27.256 23512-23512 DecorView[]             report.mem.mi.classweave_client      D  updateDecorCaptionStatus windowMode is 1
2026-03-26 17:01:27.261 23512-23512 FlutterJNI              report.mem.mi.classweave_client      D  Sending viewport metrics to the engine.
2026-03-26 17:01:27.262 23512-23512 VRI[MainActivity]       report.mem.mi.classweave_client      D  vri.reportNextDraw android.view.ViewRootImpl.performTraversals:4013 android.view.ViewRootImpl.doTraversal:2725 android.view.ViewRootImpl$TraversalRunnable.run:9812 android.view.Choreographer$CallbackRecord.run:1505 android.view.Choreographer$CallbackRecord.run:1513 
2026-03-26 17:01:27.262 23512-23512 SurfaceView             report.mem.mi.classweave_client      D  UPDATE Surface(name=SurfaceView[report.mem.mi.classweave_client/report.mem.mi.classweave_client.MainActivity])/@0x8b0f99a, mIsProjectionMode = false
2026-03-26 17:01:27.262 23512-23512 VRI[MainActivity]       report.mem.mi.classweave_client      D  vri.Setup new sync id=0 syncSeqId=0
2026-03-26 17:01:27.266 23512-23538 assweave_client         report.mem.mi.classweave_client      D  MiuiProcessManagerServiceStub setSchedFifo
2026-03-26 17:01:27.266 23512-23538 MiuiProcessManagerImpl  report.mem.mi.classweave_client      I  setSchedFifo pid:23512, mode:3
2026-03-26 17:01:27.270 23512-23538 perf_hint               report.mem.mi.classweave_client      E  Session creation failed, mPreferredRateNanos: -1
2026-03-26 17:01:27.270 23512-23512 VRI[MainActivity]       report.mem.mi.classweave_client      D  vri.reportDrawFinished syncSeqId=0 android.view.ViewRootImpl.lambda$createSyncIfNeeded$4$android-view-ViewRootImpl:4081 android.view.ViewRootImpl$$ExternalSyntheticLambda2.run:6 android.os.Handler.handleCallback:942 android.os.Handler.dispatchMessage:99 android.os.Looper.loopOnce:211 
2026-03-26 17:01:27.285 23512-23512 NearbyConnections       report.mem.mi.classweave_client      D  NFC discovery stopped.
2026-03-26 17:01:27.285 23512-23512 NearbyConnections       report.mem.mi.classweave_client      D  Invalidating dispatch state.
2026-03-26 17:01:27.285 23512-23512 NearbyConnections       report.mem.mi.classweave_client      D  Stopping NFC dispatching.
2026-03-26 17:01:27.285 23512-23512 NearbyConnections       report.mem.mi.classweave_client      D  Can't stop NFC dispatching. Not dispatching.
2026-03-26 17:01:27.290 23512-23512 DecorView[]             report.mem.mi.classweave_client      D  getWindowModeFromSystem  windowmode is 1
2026-03-26 17:01:27.290 23512-23512 DecorView[]             report.mem.mi.classweave_client      D  updateDecorCaptionStatus windowMode is 1
2026-03-26 17:01:27.294 23512-23512 FlutterJNI              report.mem.mi.classweave_client      D  Sending viewport metrics to the engine.
2026-03-26 17:01:27.302 23512-23512 FlutterJNI              report.mem.mi.classweave_client      D  Sending viewport metrics to the engine.
2026-03-26 17:01:27.304 23512-23512 DecorView[]             report.mem.mi.classweave_client      D  onWindowFocusChanged hasWindowFocus true
2026-03-26 17:01:27.304 23512-23512 HandWritingStubImpl     report.mem.mi.classweave_client      I  refreshLastKeyboardType: 1
2026-03-26 17:01:27.304 23512-23512 HandWritingStubImpl     report.mem.mi.classweave_client      I  getCurrentKeyboardType: 1
2026-03-26 17:01:27.319 23512-23512 HandWritingStubImpl     report.mem.mi.classweave_client      I  getCurrentKeyboardType: 1
2026-03-26 17:01:27.327 23512-23512 FlutterJNI              report.mem.mi.classweave_client      D  Sending viewport metrics to the engine.
2026-03-26 17:01:27.469 23512-23512 NearbyConnections       report.mem.mi.classweave_client      D  NFC discovery started.
2026-03-26 17:01:27.469 23512-23512 NearbyConnections       report.mem.mi.classweave_client      D  Invalidating dispatch state.
2026-03-26 17:01:27.469 23512-23512 NearbyConnections       report.mem.mi.classweave_client      D  Starting NFC dispatching.
2026-03-26 17:01:27.470 23512-23512 NearbyConnections       report.mem.mi.classweave_client      D  Cannot dispatch NFC events. NFC is not supported.
2026-03-26 17:01:27.470 23512-23512 CW-Nearby               report.mem.mi.classweave_client      I  Discovery started OK (service=com.classweave.bridge) — waiting for endpoints...
2026-03-26 17:01:32.129 23512-23642 ProfileInstaller        report.mem.mi.classweave_client      D  Installing profile for report.mem.mi.classweave_client
2026-03-26 17:01:34.483 23512-23512 DecorView[]             report.mem.mi.classweave_client      D  onWindowFocusChanged hasWindowFocus false
2026-03-26 17:01:35.138 23512-23512 NearbyConnections       report.mem.mi.classweave_client      D  Activity is hidden.
2026-03-26 17:01:35.139 23512-23512 NearbyConnections       report.mem.mi.classweave_client      D  Invalidating dispatch state.
2026-03-26 17:01:35.139 23512-23512 NearbyConnections       report.mem.mi.classweave_client      D  Stopping NFC dispatching.
2026-03-26 17:01:35.139 23512-23512 NearbyConnections       report.mem.mi.classweave_client      D  Can't stop NFC dispatching. Not dispatching.
2026-03-26 17:01:35.146 23512-23512 DecorView[]             report.mem.mi.classweave_client      D  onWindowFocusChanged hasWindowFocus false
2026-03-26 17:01:35.160 23512-23512 MiuiMagicP...ubHeadImpl report.mem.mi.classweave_client      W  MiuiMagicPointerUtilsStubHeadImpl has been initialized !!
2026-03-26 17:01:35.523 23512-23541 ContentCatcherManager   report.mem.mi.classweave_client      E  failed to get ContentCatcherService.
2026-03-26 17:01:39.044 23704-23704 Zygote                  report.mem.mi.classweave_client      E  process_name_ptr:23704 report.mem.mi.classweave_client
2026-03-26 17:01:39.049 23704-23704 assweave_client         report.mem.mi.classweave_client      I  Late-enabling -Xcheck:jni
2026-03-26 17:01:39.070 23704-23704 System.err              report.mem.mi.classweave_client      W  android.system.ErrnoException: open failed: ENOENT (No such file or directory)
2026-03-26 17:01:39.070 23704-23704 System.err              report.mem.mi.classweave_client      W  	at libcore.io.Linux.open(Native Method)
2026-03-26 17:01:39.070 23704-23704 System.err              report.mem.mi.classweave_client      W  	at libcore.io.ForwardingOs.open(ForwardingOs.java:563)
2026-03-26 17:01:39.070 23704-23704 System.err              report.mem.mi.classweave_client      W  	at libcore.io.BlockGuardOs.open(BlockGuardOs.java:274)
2026-03-26 17:01:39.070 23704-23704 System.err              report.mem.mi.classweave_client      W  	at libcore.io.ForwardingOs.open(ForwardingOs.java:563)
2026-03-26 17:01:39.070 23704-23704 System.err              report.mem.mi.classweave_client      W  	at android.app.ActivityThread$AndroidOs.open(ActivityThread.java:8381)
2026-03-26 17:01:39.070 23704-23704 System.err              report.mem.mi.classweave_client      W  	at android.system.Os.open(Os.java:494)
2026-03-26 17:01:39.070 23704-23704 System.err              report.mem.mi.classweave_client      W  	at android.os.perfdebug.PerfDebugMonitorImpl.monitorVersionControl(PerfDebugMonitorImpl.java:206)
2026-03-26 17:01:39.070 23704-23704 System.err              report.mem.mi.classweave_client      W  	at android.os.perfdebug.PerfDebugMonitorImpl.prepareMonitor(PerfDebugMonitorImpl.java:187)
2026-03-26 17:01:39.070 23704-23704 System.err              report.mem.mi.classweave_client      W  	at android.app.ActivityThread.main(ActivityThread.java:8468)
2026-03-26 17:01:39.070 23704-23704 System.err              report.mem.mi.classweave_client      W  	at java.lang.reflect.Method.invoke(Native Method)
2026-03-26 17:01:39.070 23704-23704 System.err              report.mem.mi.classweave_client      W  	at com.android.internal.os.RuntimeInit$MethodAndArgsCaller.run(RuntimeInit.java:561)
2026-03-26 17:01:39.070 23704-23704 System.err              report.mem.mi.classweave_client      W  	at com.android.internal.os.ZygoteInit.main(ZygoteInit.java:954)
2026-03-26 17:01:39.071 23704-23704 MessageMonitor          report.mem.mi.classweave_client      I  Load libmiui_runtime
2026-03-26 17:01:39.083 23704-23704 re-initialized>         report.mem.mi.classweave_client      W  type=1400 audit(0.0:34794): avc: granted { execute } for path="/data/data/report.mem.mi.classweave_client/code_cache/startup_agents/a82ed9e3-agent.so" dev="dm-39" ino=1105805 scontext=u:r:untrusted_app:s0:c166,c256,c512,c768 tcontext=u:object_r:app_data_file:s0:c166,c256,c512,c768 tclass=file app=report.mem.mi.classweave_client
2026-03-26 17:01:39.086 23704-23720 AppScoutStateMachine    report.mem.mi.classweave_client      D  23704-ScoutStateMachinecreated
2026-03-26 17:01:39.090 23704-23704 assweave_client         report.mem.mi.classweave_client      W  DexFile /data/data/report.mem.mi.classweave_client/code_cache/.studio/instruments-2fd5708c.jar is in boot class path but is not in a known location
2026-03-26 17:01:39.095 23704-23704 assweave_client         report.mem.mi.classweave_client      W  Redefining intrinsic method java.lang.Thread java.lang.Thread.currentThread(). This may cause the unexpected use of the original definition of java.lang.Thread java.lang.Thread.currentThread()in methods that have already been compiled.
2026-03-26 17:01:39.095 23704-23704 assweave_client         report.mem.mi.classweave_client      W  Redefining intrinsic method boolean java.lang.Thread.interrupted(). This may cause the unexpected use of the original definition of boolean java.lang.Thread.interrupted()in methods that have already been compiled.
2026-03-26 17:01:39.097 23704-23704 Compatibil...geReporter report.mem.mi.classweave_client      D  Compat change id reported: 171979766; UID 10166; state: ENABLED
2026-03-26 17:01:39.106 23704-23704 ziparchive              report.mem.mi.classweave_client      W  Unable to open '/data/data/report.mem.mi.classweave_client/code_cache/.overlay/base.apk/classes8.dm': No such file or directory
2026-03-26 17:01:39.106 23704-23704 ziparchive              report.mem.mi.classweave_client      W  Unable to open '/data/app/~~3xUUODQlXUTyGzlhUM_8Bg==/report.mem.mi.classweave_client-14nOx5plX28mTsBYGr2UnQ==/base.dm': No such file or directory
2026-03-26 17:01:39.107 23704-23704 ziparchive              report.mem.mi.classweave_client      W  Unable to open '/data/app/~~3xUUODQlXUTyGzlhUM_8Bg==/report.mem.mi.classweave_client-14nOx5plX28mTsBYGr2UnQ==/base.dm': No such file or directory
2026-03-26 17:01:39.202 23704-23704 Perf                    report.mem.mi.classweave_client      I  Connecting to perf service.
2026-03-26 17:01:39.205 23704-23704 GraphicsEnvironment     report.mem.mi.classweave_client      V  ANGLE Developer option for 'report.mem.mi.classweave_client' set to: 'default'
2026-03-26 17:01:39.205 23704-23704 GraphicsEnvironment     report.mem.mi.classweave_client      V  ANGLE GameManagerService for report.mem.mi.classweave_client: false
2026-03-26 17:01:39.205 23704-23704 GraphicsEnvironment     report.mem.mi.classweave_client      V  App is not on the allowlist for updatable production driver.
2026-03-26 17:01:39.207 23704-23704 ForceDarkHelperStubImpl report.mem.mi.classweave_client      I  initialize for report.mem.mi.classweave_client , ForceDarkOrigin
2026-03-26 17:01:39.208 23704-23704 assweave_client         report.mem.mi.classweave_client      D  JNI_OnLoad success
2026-03-26 17:01:39.208 23704-23704 MiuiForceDarkConfig     report.mem.mi.classweave_client      I  setConfig density:2.750000, mainRule:0, secondaryRule:0, tertiaryRule:0
2026-03-26 17:01:39.210 23704-23704 NetworkSecurityConfig   report.mem.mi.classweave_client      D  No Network Security Config specified, using platform default
2026-03-26 17:01:39.210 23704-23704 NetworkSecurityConfig   report.mem.mi.classweave_client      D  No Network Security Config specified, using platform default
2026-03-26 17:01:39.235 23704-23704 libc                    report.mem.mi.classweave_client      W  Access denied finding property "ro.vendor.df.effect.conflict"
2026-03-26 17:01:39.242 23704-23735 ResourceExtractor       report.mem.mi.classweave_client      I  Found extracted resources res_timestamp-1-1774515187404
2026-03-26 17:01:39.244 23704-23734 FlutterJNI              report.mem.mi.classweave_client      D  Beginning load of flutter...
2026-03-26 17:01:39.249 23704-23734 FlutterJNI              report.mem.mi.classweave_client      D  flutter (null) was loaded normally!
2026-03-26 17:01:39.260 23704-23733 ViewContentFactory      report.mem.mi.classweave_client      D  initViewContentFetcherClass
2026-03-26 17:01:39.260 23704-23733 ViewContentFactory      report.mem.mi.classweave_client      D  getInterceptorPackageInfo
2026-03-26 17:01:39.260 23704-23733 ViewContentFactory      report.mem.mi.classweave_client      D  getInitialApplication took 1ms
2026-03-26 17:01:39.261 23704-23733 ViewContentFactory      report.mem.mi.classweave_client      D  packageInfo.packageName: com.miui.catcherpatch
2026-03-26 17:01:39.265 23704-23704 assweave_client         report.mem.mi.classweave_client      W  Accessing hidden method Landroid/window/BackEvent;->getTouchX()F (blocked, linking, denied)
2026-03-26 17:01:39.265 23704-23704 assweave_client         report.mem.mi.classweave_client      W  Accessing hidden method Landroid/window/BackEvent;->getTouchY()F (blocked, linking, denied)
2026-03-26 17:01:39.265 23704-23704 assweave_client         report.mem.mi.classweave_client      W  Accessing hidden method Landroid/window/BackEvent;->getProgress()F (blocked, linking, denied)
2026-03-26 17:01:39.265 23704-23704 assweave_client         report.mem.mi.classweave_client      W  Accessing hidden method Landroid/window/BackEvent;->getSwipeEdge()I (blocked, linking, denied)
2026-03-26 17:01:39.265 23704-23704 assweave_client         report.mem.mi.classweave_client      W  Accessing hidden method Landroid/window/BackEvent;->getProgress()F (blocked, linking, denied)
2026-03-26 17:01:39.265 23704-23704 assweave_client         report.mem.mi.classweave_client      W  Accessing hidden method Landroid/window/BackEvent;->getSwipeEdge()I (blocked, linking, denied)
2026-03-26 17:01:39.267 23704-23733 ViewContentFactory      report.mem.mi.classweave_client      D  initViewContentFetcherClass took 7ms
2026-03-26 17:01:39.267 23704-23733 ContentCatcher          report.mem.mi.classweave_client      I  ViewContentFetcher : ViewContentFetcher
2026-03-26 17:01:39.267 23704-23733 ViewContentFactory      report.mem.mi.classweave_client      D  createInterceptor took 8ms
2026-03-26 17:01:39.268 23704-23733 ContentCatcherManager   report.mem.mi.classweave_client      E  failed to get ContentCatcherService.
2026-03-26 17:01:39.269 23704-23733 ContentCatcherManager   report.mem.mi.classweave_client      E  failed to get ContentCatcherService.
2026-03-26 17:01:39.295 23704-23737 vulkan                  report.mem.mi.classweave_client      D  searching for layers in '/data/app/~~3xUUODQlXUTyGzlhUM_8Bg==/report.mem.mi.classweave_client-14nOx5plX28mTsBYGr2UnQ==/lib/arm64'
2026-03-26 17:01:39.295 23704-23737 vulkan                  report.mem.mi.classweave_client      D  searching for layers in '/data/app/~~3xUUODQlXUTyGzlhUM_8Bg==/report.mem.mi.classweave_client-14nOx5plX28mTsBYGr2UnQ==/base.apk!/lib/arm64-v8a'
2026-03-26 17:01:39.298 23704-23737 vulkan                  report.mem.mi.classweave_client      D  added global layer 'VK_LAYER_KHRONOS_validation' from library '/data/app/~~3xUUODQlXUTyGzlhUM_8Bg==/report.mem.mi.classweave_client-14nOx5plX28mTsBYGr2UnQ==/base.apk!/lib/arm64-v8a/libVkLayer_khronos_validation.so'
2026-03-26 17:01:39.308 23704-23737 AdrenoVK-0              report.mem.mi.classweave_client      I  ===== BEGIN DUMP OF OVERRIDDEN SETTINGS =====
2026-03-26 17:01:39.308 23704-23737 AdrenoVK-0              report.mem.mi.classweave_client      I  ===== END DUMP OF OVERRIDDEN SETTINGS =====
2026-03-26 17:01:39.309 23704-23737 AdrenoVK-0              report.mem.mi.classweave_client      I  QUALCOMM build          : db3d445dbc, Ia06b22fa1a
                                                                                                    Build Date              : 10/04/21
                                                                                                    Shader Compiler Version : EV031.32.02.16
                                                                                                    Local Branch            : 
                                                                                                    Remote Branch           : 
                                                                                                    Remote Branch           : 
                                                                                                    Reconstruct Branch      : 
2026-03-26 17:01:39.309 23704-23737 AdrenoVK-0              report.mem.mi.classweave_client      I  Build Config            : S P 10.0.7 AArch64
2026-03-26 17:01:39.309 23704-23737 AdrenoVK-0              report.mem.mi.classweave_client      I  Driver Path             : /vendor/lib64/hw/vulkan.adreno.so
2026-03-26 17:01:39.314 23704-23737 flutter                 report.mem.mi.classweave_client      I  [IMPORTANT:flutter/shell/platform/android/android_context_vk_impeller.cc(62)] Using the Impeller rendering backend (Vulkan).
2026-03-26 17:01:39.315 23704-23737 AdrenoGLES-0            report.mem.mi.classweave_client      I  QUALCOMM build                   : db3d445dbc, Ia06b22fa1a
                                                                                                    Build Date                       : 10/04/21
                                                                                                    OpenGL ES Shader Compiler Version: EV031.32.02.16
                                                                                                    Local Branch                     : 
                                                                                                    Remote Branch                    : 
                                                                                                    Remote Branch                    : 
                                                                                                    Reconstruct Branch               : 
2026-03-26 17:01:39.315 23704-23737 AdrenoGLES-0            report.mem.mi.classweave_client      I  Build Config                     : S P 10.0.7 AArch64
2026-03-26 17:01:39.315 23704-23737 AdrenoGLES-0            report.mem.mi.classweave_client      I  Driver Path                      : /vendor/lib64/egl/libGLESv2_adreno.so
2026-03-26 17:01:39.320 23704-23737 AdrenoGLES-0            report.mem.mi.classweave_client      I  PFP: 0x016dd093, ME: 0x00000000
2026-03-26 17:01:39.334 23704-23737 libc                    report.mem.mi.classweave_client      W  Access denied finding property "vendor.migl.debug"
2026-03-26 17:01:39.337 23704-23737 flutter                 report.mem.mi.classweave_client      I  [IMPORTANT:flutter/shell/platform/android/android_context_gl_impeller.cc(104)] Using the Impeller rendering backend (OpenGLES).
2026-03-26 17:01:39.385 23704-23750 flutter                 report.mem.mi.classweave_client      I  The Dart VM service is listening on http://127.0.0.1:37495/KcxXPffJ9Fc=/
2026-03-26 17:01:39.487 23704-23704 NearbyConnections       report.mem.mi.classweave_client      D  NfcDispatcher created.
2026-03-26 17:01:39.488 23704-23704 CW-Nearby               report.mem.mi.classweave_client      I  Plugin registered
2026-03-26 17:01:39.510 23704-23704 assweave_client         report.mem.mi.classweave_client      W  Accessing hidden method Landroid/view/accessibility/AccessibilityNodeInfo;->getSourceNodeId()J (unsupported,test-api, reflection, allowed)
2026-03-26 17:01:39.510 23704-23704 assweave_client         report.mem.mi.classweave_client      W  Accessing hidden method Landroid/view/accessibility/AccessibilityRecord;->getSourceNodeId()J (unsupported, reflection, allowed)
2026-03-26 17:01:39.510 23704-23704 assweave_client         report.mem.mi.classweave_client      W  Accessing hidden field Landroid/view/accessibility/AccessibilityNodeInfo;->mChildNodeIds:Landroid/util/LongArray; (unsupported, reflection, allowed)
2026-03-26 17:01:39.510 23704-23704 assweave_client         report.mem.mi.classweave_client      W  Accessing hidden method Landroid/util/LongArray;->get(I)J (unsupported, reflection, allowed)
2026-03-26 17:01:39.518 23704-23704 FlutterRenderer         report.mem.mi.classweave_client      D  Width is zero. 0,0
2026-03-26 17:01:39.519 23704-23704 IS_CTS_MODE             report.mem.mi.classweave_client      D  false
2026-03-26 17:01:39.519 23704-23704 MULTI_WINDOW_ENABLED    report.mem.mi.classweave_client      D  false
2026-03-26 17:01:39.521 23704-23704 DecorView[]             report.mem.mi.classweave_client      D  getWindowModeFromSystem  windowmode is 1
2026-03-26 17:01:39.524 23704-23704 NearbyConnections       report.mem.mi.classweave_client      D  Activity is visible.
2026-03-26 17:01:39.524 23704-23704 NearbyConnections       report.mem.mi.classweave_client      D  Invalidating dispatch state.
2026-03-26 17:01:39.524 23704-23704 NearbyConnections       report.mem.mi.classweave_client      D  Stopping NFC dispatching.
2026-03-26 17:01:39.524 23704-23704 NearbyConnections       report.mem.mi.classweave_client      D  Can't stop NFC dispatching. Not dispatching.
2026-03-26 17:01:39.539 23704-23704 DecorView[]             report.mem.mi.classweave_client      D  getWindowModeFromSystem  windowmode is 1
2026-03-26 17:01:39.539 23704-23704 DecorView[]             report.mem.mi.classweave_client      D  updateDecorCaptionStatus windowMode is 1
2026-03-26 17:01:39.971 23704-23704 flutter                 report.mem.mi.classweave_client      I  [Nearby-Dart] EventChannel listener attached
2026-03-26 17:01:40.129 23704-23704 Looper                  report.mem.mi.classweave_client      W  PerfMonitor looperActivity : package=report.mem.mi.classweave_client/.MainActivity time=0ms latency=1049ms running=0ms  procState=-1  historyMsgCount=4
2026-03-26 17:01:40.269 23704-23704 flutter                 report.mem.mi.classweave_client      I  [Nearby-Dart] startDiscovery
2026-03-26 17:01:40.272 23704-23704 flutter                 report.mem.mi.classweave_client      I  [Session] Transport state: TransportState.discovering (phase: SessionPhase.disconnected, wantConnect: false)
2026-03-26 17:01:40.273 23704-23704 FramePredict            report.mem.mi.classweave_client      D  FramePredict init: false
2026-03-26 17:01:40.273 23704-23704 Choreographer           report.mem.mi.classweave_client      I  Skipped 94 frames!  The application may be doing too much work on its main thread.
2026-03-26 17:01:40.305 23704-23704 FlutterRenderer         report.mem.mi.classweave_client      D  Width is zero. 0,0
2026-03-26 17:01:40.316 23704-23704 FlutterJNI              report.mem.mi.classweave_client      D  Sending viewport metrics to the engine.
2026-03-26 17:01:40.319 23704-23730 libEGL                  report.mem.mi.classweave_client      E  pre_cache appList: ,,,
2026-03-26 17:01:40.322 23704-23704 VRI[MainActivity]       report.mem.mi.classweave_client      D  vri.reportNextDraw android.view.ViewRootImpl.performTraversals:4013 android.view.ViewRootImpl.doTraversal:2725 android.view.ViewRootImpl$TraversalRunnable.run:9812 android.view.Choreographer$CallbackRecord.run:1505 android.view.Choreographer$CallbackRecord.run:1513 
2026-03-26 17:01:40.322 23704-23704 SurfaceView             report.mem.mi.classweave_client      D  UPDATE null, mIsCastMode = false
2026-03-26 17:01:40.327 23704-23737 libEGL                  report.mem.mi.classweave_client      E  pre_cache appList: ,,,
2026-03-26 17:01:40.380 23704-23704 Looper                  report.mem.mi.classweave_client      W  PerfMonitor doFrame : time=107ms vsyncFrame=0 latency=1051ms procState=-1 historyMsgCount=4
2026-03-26 17:01:40.462 23704-23737 libboost                report.mem.mi.classweave_client      E  fail to open node: No such file or directory
2026-03-26 17:01:40.468 23704-23725 assweave_client         report.mem.mi.classweave_client      I  ProcessProfilingInfo new_methods=0 is saved saved_to_disk=0 resolve_classes_delay=8000
2026-03-26 17:01:40.483 23704-23704 CW-Nearby               report.mem.mi.classweave_client      I  EventChannel onListen — sink ready
2026-03-26 17:01:40.486 23704-23704 CW-Nearby               report.mem.mi.classweave_client      D  MethodChannel call: startDiscovery
2026-03-26 17:01:40.486 23704-23704 CW-Nearby               report.mem.mi.classweave_client      I  startDiscovery() called
2026-03-26 17:01:40.487 23704-23704 CW-Nearby               report.mem.mi.classweave_client      I  All permissions granted, proceeding to doStartDiscovery
2026-03-26 17:01:40.488 23704-23704 CW-Nearby               report.mem.mi.classweave_client      I  doStartDiscovery: SERVICE_ID=com.classweave.bridge, strategy=P2P_STAR
2026-03-26 17:01:40.497 23704-23704 CW-Nearby               report.mem.mi.classweave_client      I  Permission state (API 33):
                                                                                                      ACCESS_FINE_LOCATION = GRANTED
                                                                                                      ACCESS_COARSE_LOCATION = GRANTED
                                                                                                      BLUETOOTH_ADVERTISE = GRANTED
                                                                                                      BLUETOOTH_CONNECT = GRANTED
                                                                                                      BLUETOOTH_SCAN = GRANTED
                                                                                                      NEARBY_WIFI_DEVICES = GRANTED
                                                                                                      BT_ENABLED = true
                                                                                                      LOCATION_ENABLED = true
2026-03-26 17:01:40.513 23704-23704 DecorView[]             report.mem.mi.classweave_client      D  getWindowModeFromSystem  windowmode is 1
2026-03-26 17:01:40.513 23704-23704 DecorView[]             report.mem.mi.classweave_client      D  updateDecorCaptionStatus windowMode is 1
2026-03-26 17:01:40.517 23704-23704 FlutterJNI              report.mem.mi.classweave_client      D  Sending viewport metrics to the engine.
2026-03-26 17:01:40.518 23704-23704 VRI[MainActivity]       report.mem.mi.classweave_client      D  vri.reportNextDraw android.view.ViewRootImpl.performTraversals:4013 android.view.ViewRootImpl.doTraversal:2725 android.view.ViewRootImpl$TraversalRunnable.run:9812 android.view.Choreographer$CallbackRecord.run:1505 android.view.Choreographer$CallbackRecord.run:1513 
2026-03-26 17:01:40.518 23704-23704 SurfaceView             report.mem.mi.classweave_client      D  UPDATE Surface(name=SurfaceView[report.mem.mi.classweave_client/report.mem.mi.classweave_client.MainActivity])/@0x8b0f99a, mIsProjectionMode = false
2026-03-26 17:01:40.519 23704-23704 VRI[MainActivity]       report.mem.mi.classweave_client      D  vri.Setup new sync id=0 syncSeqId=0
2026-03-26 17:01:40.521 23704-23730 assweave_client         report.mem.mi.classweave_client      D  MiuiProcessManagerServiceStub setSchedFifo
2026-03-26 17:01:40.521 23704-23730 MiuiProcessManagerImpl  report.mem.mi.classweave_client      I  setSchedFifo pid:23704, mode:3
2026-03-26 17:01:40.525 23704-23730 perf_hint               report.mem.mi.classweave_client      E  Session creation failed, mPreferredRateNanos: -1
2026-03-26 17:01:40.526 23704-23704 VRI[MainActivity]       report.mem.mi.classweave_client      D  vri.reportDrawFinished syncSeqId=0 android.view.ViewRootImpl.lambda$createSyncIfNeeded$4$android-view-ViewRootImpl:4081 android.view.ViewRootImpl$$ExternalSyntheticLambda2.run:6 android.os.Handler.handleCallback:942 android.os.Handler.dispatchMessage:99 android.os.Looper.loopOnce:211 
2026-03-26 17:01:40.545 23704-23704 NearbyConnections       report.mem.mi.classweave_client      D  NFC discovery stopped.
2026-03-26 17:01:40.545 23704-23704 NearbyConnections       report.mem.mi.classweave_client      D  Invalidating dispatch state.
2026-03-26 17:01:40.545 23704-23704 NearbyConnections       report.mem.mi.classweave_client      D  Stopping NFC dispatching.
2026-03-26 17:01:40.545 23704-23704 NearbyConnections       report.mem.mi.classweave_client      D  Can't stop NFC dispatching. Not dispatching.
2026-03-26 17:01:40.553 23704-23704 NearbyConnections       report.mem.mi.classweave_client      D  NFC discovery started.
2026-03-26 17:01:40.553 23704-23704 NearbyConnections       report.mem.mi.classweave_client      D  Invalidating dispatch state.
2026-03-26 17:01:40.553 23704-23704 NearbyConnections       report.mem.mi.classweave_client      D  Starting NFC dispatching.
2026-03-26 17:01:40.553 23704-23704 NearbyConnections       report.mem.mi.classweave_client      D  Cannot dispatch NFC events. NFC is not supported.
2026-03-26 17:01:40.555 23704-23704 CW-Nearby               report.mem.mi.classweave_client      I  Discovery started OK (service=com.classweave.bridge) — waiting for endpoints...
2026-03-26 17:01:40.556 23704-23704 DecorView[]             report.mem.mi.classweave_client      D  getWindowModeFromSystem  windowmode is 1
2026-03-26 17:01:40.556 23704-23704 DecorView[]             report.mem.mi.classweave_client      D  updateDecorCaptionStatus windowMode is 1
2026-03-26 17:01:40.562 23704-23704 FlutterJNI              report.mem.mi.classweave_client      D  Sending viewport metrics to the engine.
2026-03-26 17:01:40.564 23704-23704 DecorView[]             report.mem.mi.classweave_client      D  onWindowFocusChanged hasWindowFocus true
2026-03-26 17:01:40.564 23704-23704 HandWritingStubImpl     report.mem.mi.classweave_client      I  refreshLastKeyboardType: 1
2026-03-26 17:01:40.565 23704-23704 HandWritingStubImpl     report.mem.mi.classweave_client      I  getCurrentKeyboardType: 1
2026-03-26 17:01:40.581 23704-23704 FlutterJNI              report.mem.mi.classweave_client      D  Sending viewport metrics to the engine.
2026-03-26 17:01:40.583 23704-23704 HandWritingStubImpl     report.mem.mi.classweave_client      I  getCurrentKeyboardType: 1
2026-03-26 17:01:45.713 23704-23775 ProfileInstaller        report.mem.mi.classweave_client      D  Installing profile for report.mem.mi.classweave_client
2026-03-26 17:01:57.608 23704-23715 assweave_client         report.mem.mi.classweave_client      I  This is non sticky GC, maxfree is 8388608 minfree is 2097152
2026-03-26 17:01:57.609 23704-23717 System                  report.mem.mi.classweave_client      W  A resource failed to call close. 
2026-03-26 17:02:03.247 23704-23704 OnBackInvokedCallback   report.mem.mi.classweave_client      W  OnBackInvokedCallback is not enabled for the application.
                                                                                                    Set 'android:enableOnBackInvokedCallback="true"' in the application manifest.
2026-03-26 17:02:03.317 23704-23704 HandWritingStubImpl     report.mem.mi.classweave_client      I  refreshLastKeyboardType: 1
2026-03-26 17:02:03.320 23704-23704 HandWritingStubImpl     report.mem.mi.classweave_client      I  getCurrentKeyboardType: 1
2026-03-26 17:02:03.322 23704-23704 InputMethodManager      report.mem.mi.classweave_client      D  showSoftInput() view=io.flutter.embedding.android.FlutterView{bcc7520 VFE...... .F....ID 0,0-1080,2296 #1 aid=1073741824} flags=0 reason=SHOW_SOFT_INPUT
2026-03-26 17:02:03.342 23704-23704 InputMethodManager      report.mem.mi.classweave_client      D  showSoftInput() view=io.flutter.embedding.android.FlutterView{bcc7520 VFE...... .F....ID 0,0-1080,2296 #1 aid=1073741824} flags=0 reason=SHOW_SOFT_INPUT
2026-03-26 17:02:03.347 23704-23704 AssistStructure         report.mem.mi.classweave_client      I  Flattened final assist data: 472 bytes, containing 1 windows, 3 views
2026-03-26 17:02:03.359 23704-23704 OnBackInvokedCallback   report.mem.mi.classweave_client      W  OnBackInvokedCallback is not enabled for the application.
                                                                                                    Set 'android:enableOnBackInvokedCallback="true"' in the application manifest.
2026-03-26 17:02:03.422 23704-23704 InsetsController        report.mem.mi.classweave_client      D  show(ime(), fromIme=true)
2026-03-26 17:02:03.423 23704-23704 InsetsController        report.mem.mi.classweave_client      D  show(ime(), fromIme=true)
2026-03-26 17:02:03.427 23704-23704 FlutterJNI              report.mem.mi.classweave_client      D  Sending viewport metrics to the engine.
2026-03-26 17:02:03.437 23704-23704 FlutterJNI              report.mem.mi.classweave_client      D  Sending viewport metrics to the engine.
2026-03-26 17:02:03.448 23704-23704 FlutterJNI              report.mem.mi.classweave_client      D  Sending viewport metrics to the engine.
2026-03-26 17:02:03.460 23704-23704 FlutterJNI              report.mem.mi.classweave_client      D  Sending viewport metrics to the engine.
2026-03-26 17:02:03.473 23704-23704 FlutterJNI              report.mem.mi.classweave_client      D  Sending viewport metrics to the engine.
2026-03-26 17:02:03.481 23704-23704 FlutterJNI              report.mem.mi.classweave_client      D  Sending viewport metrics to the engine.
2026-03-26 17:02:03.497 23704-23704 FlutterJNI              report.mem.mi.classweave_client      D  Sending viewport metrics to the engine.
2026-03-26 17:02:03.503 23704-23704 FlutterJNI              report.mem.mi.classweave_client      D  Sending viewport metrics to the engine.
2026-03-26 17:02:03.518 23704-23704 FlutterJNI              report.mem.mi.classweave_client      D  Sending viewport metrics to the engine.
2026-03-26 17:02:03.526 23704-23704 FlutterJNI              report.mem.mi.classweave_client      D  Sending viewport metrics to the engine.
2026-03-26 17:02:03.542 23704-23704 FlutterJNI              report.mem.mi.classweave_client      D  Sending viewport metrics to the engine.
2026-03-26 17:02:03.549 23704-23704 FlutterJNI              report.mem.mi.classweave_client      D  Sending viewport metrics to the engine.
2026-03-26 17:02:03.565 23704-23704 FlutterJNI              report.mem.mi.classweave_client      D  Sending viewport metrics to the engine.
2026-03-26 17:02:03.570 23704-23704 FlutterJNI              report.mem.mi.classweave_client      D  Sending viewport metrics to the engine.
2026-03-26 17:02:03.583 23704-23704 FlutterJNI              report.mem.mi.classweave_client      D  Sending viewport metrics to the engine.
2026-03-26 17:02:03.594 23704-23704 FlutterJNI              report.mem.mi.classweave_client      D  Sending viewport metrics to the engine.
2026-03-26 17:02:03.608 23704-23704 FlutterJNI              report.mem.mi.classweave_client      D  Sending viewport metrics to the engine.
2026-03-26 17:02:03.615 23704-23704 FlutterJNI              report.mem.mi.classweave_client      D  Sending viewport metrics to the engine.
2026-03-26 17:02:03.628 23704-23704 FlutterJNI              report.mem.mi.classweave_client      D  Sending viewport metrics to the engine.
2026-03-26 17:02:03.638 23704-23704 FlutterJNI              report.mem.mi.classweave_client      D  Sending viewport metrics to the engine.
2026-03-26 17:02:03.654 23704-23704 FlutterJNI              report.mem.mi.classweave_client      D  Sending viewport metrics to the engine.
2026-03-26 17:02:03.659 23704-23704 FlutterJNI              report.mem.mi.classweave_client      D  Sending viewport metrics to the engine.
2026-03-26 17:02:03.673 23704-23704 FlutterJNI              report.mem.mi.classweave_client      D  Sending viewport metrics to the engine.
2026-03-26 17:02:03.682 23704-23704 FlutterJNI              report.mem.mi.classweave_client      D  Sending viewport metrics to the engine.
2026-03-26 17:02:03.698 23704-23704 FlutterJNI              report.mem.mi.classweave_client      D  Sending viewport metrics to the engine.
2026-03-26 17:02:03.705 23704-23704 FlutterJNI              report.mem.mi.classweave_client      D  Sending viewport metrics to the engine.
2026-03-26 17:02:03.720 23704-23704 FlutterJNI              report.mem.mi.classweave_client      D  Sending viewport metrics to the engine.
2026-03-26 17:02:03.727 23704-23704 FlutterJNI              report.mem.mi.classweave_client      D  Sending viewport metrics to the engine.
2026-03-26 17:02:03.727 23704-23704 FlutterJNI              report.mem.mi.classweave_client      D  Sending viewport metrics to the engine.
2026-03-26 17:02:04.551 23704-23704 FlutterJNI              report.mem.mi.classweave_client      D  Sending viewport metrics to the engine.
2026-03-26 17:02:04.567 23704-23704 FlutterJNI              report.mem.mi.classweave_client      D  Sending viewport metrics to the engine.
2026-03-26 17:02:04.571 23704-23704 FlutterJNI              report.mem.mi.classweave_client      D  Sending viewport metrics to the engine.
2026-03-26 17:02:04.585 23704-23704 FlutterJNI              report.mem.mi.classweave_client      D  Sending viewport metrics to the engine.
2026-03-26 17:02:04.593 23704-23704 FlutterJNI              report.mem.mi.classweave_client      D  Sending viewport metrics to the engine.
2026-03-26 17:02:04.611 23704-23704 FlutterJNI              report.mem.mi.classweave_client      D  Sending viewport metrics to the engine.
2026-03-26 17:02:04.616 23704-23704 FlutterJNI              report.mem.mi.classweave_client      D  Sending viewport metrics to the engine.
2026-03-26 17:02:04.629 23704-23704 FlutterJNI              report.mem.mi.classweave_client      D  Sending viewport metrics to the engine.
2026-03-26 17:02:04.638 23704-23704 FlutterJNI              report.mem.mi.classweave_client      D  Sending viewport metrics to the engine.
2026-03-26 17:02:04.650 23704-23714 assweave_client         report.mem.mi.classweave_client      I  Compiler allocated 4962KB to compile void android.view.ViewRootImpl.performTraversals()
2026-03-26 17:02:04.654 23704-23704 FlutterJNI              report.mem.mi.classweave_client      D  Sending viewport metrics to the engine.
2026-03-26 17:02:04.660 23704-23704 FlutterJNI              report.mem.mi.classweave_client      D  Sending viewport metrics to the engine.
2026-03-26 17:02:04.694 23704-23704 FlutterJNI              report.mem.mi.classweave_client      D  Sending viewport metrics to the engine.
2026-03-26 17:02:04.706 23704-23704 FlutterJNI              report.mem.mi.classweave_client      D  Sending viewport metrics to the engine.
2026-03-26 17:02:04.718 23704-23704 FlutterJNI              report.mem.mi.classweave_client      D  Sending viewport metrics to the engine.
2026-03-26 17:02:04.727 23704-23704 FlutterJNI              report.mem.mi.classweave_client      D  Sending viewport metrics to the engine.
2026-03-26 17:02:04.738 23704-23704 FlutterJNI              report.mem.mi.classweave_client      D  Sending viewport metrics to the engine.
2026-03-26 17:02:04.750 23704-23704 FlutterJNI              report.mem.mi.classweave_client      D  Sending viewport metrics to the engine.
2026-03-26 17:02:04.760 23704-23704 FlutterJNI              report.mem.mi.classweave_client      D  Sending viewport metrics to the engine.
2026-03-26 17:02:04.771 23704-23704 FlutterJNI              report.mem.mi.classweave_client      D  Sending viewport metrics to the engine.
2026-03-26 17:02:04.789 23704-23704 FlutterJNI              report.mem.mi.classweave_client      D  Sending viewport metrics to the engine.
2026-03-26 17:02:04.795 23704-23704 FlutterJNI              report.mem.mi.classweave_client      D  Sending viewport metrics to the engine.
2026-03-26 17:02:04.821 23704-23704 FlutterJNI              report.mem.mi.classweave_client      D  Sending viewport metrics to the engine.
2026-03-26 17:02:04.826 23704-23704 FlutterJNI              report.mem.mi.classweave_client      D  Sending viewport metrics to the engine.
2026-03-26 17:02:04.838 23704-23704 FlutterJNI              report.mem.mi.classweave_client      D  Sending viewport metrics to the engine.
2026-03-26 17:02:04.851 23704-23704 FlutterJNI              report.mem.mi.classweave_client      D  Sending viewport metrics to the engine.
2026-03-26 17:02:04.851 23704-23704 FlutterJNI              report.mem.mi.classweave_client      D  Sending viewport metrics to the engine.
2026-03-26 17:02:04.851 23704-23704 HandWritingStubImpl     report.mem.mi.classweave_client      I  getCurrentKeyboardType: 1
```

## Prompt 15

```text
--------- beginning of kernel
--------- beginning of system
--------- beginning of crash
2026-03-26 14:17:49.749  2800-2800  AndroidRuntime          pid-2800                             E  FATAL EXCEPTION: main
                                                                                                    Process: com.android.gallery3d, PID: 2800
                                                                                                    java.lang.RuntimeException: Unable to start receiver com.android.gallery3d.app.PackagesMonitor: android.app.BackgroundServiceStartNotAllowedException: Not allowed to start service Intent { act=android.intent.action.PACKAGE_CHANGED dat=package:com.classweave.bridge flg=0x5000010 cmp=com.android.gallery3d/.app.PackagesMonitor$AsyncService (has extras) }: app is in background uid UidRecord{d650316 u0a70 RCVR idle change:idle|uncached procs:0 seq(0,0,0)}
                                                                                                    	at android.app.ActivityThread.handleReceiver(ActivityThread.java:4384)
                                                                                                    	at android.app.ActivityThread.access$1600(ActivityThread.java:256)
                                                                                                    	at android.app.ActivityThread$H.handleMessage(ActivityThread.java:2102)
                                                                                                    	at android.os.Handler.dispatchMessage(Handler.java:106)
                                                                                                    	at android.os.Looper.loopOnce(Looper.java:201)
                                                                                                    	at android.os.Looper.loop(Looper.java:288)
                                                                                                    	at android.app.ActivityThread.main(ActivityThread.java:7870)
                                                                                                    	at java.lang.reflect.Method.invoke(Native Method)
                                                                                                    	at com.android.internal.os.RuntimeInit$MethodAndArgsCaller.run(RuntimeInit.java:548)
                                                                                                    	at com.android.internal.os.ZygoteInit.main(ZygoteInit.java:1003)
                                                                                                    Caused by: android.app.BackgroundServiceStartNotAllowedException: Not allowed to start service Intent { act=android.intent.action.PACKAGE_CHANGED dat=package:com.classweave.bridge flg=0x5000010 cmp=com.android.gallery3d/.app.PackagesMonitor$AsyncService (has extras) }: app is in background uid UidRecord{d650316 u0a70 RCVR idle change:idle|uncached procs:0 seq(0,0,0)}
                                                                                                    	at android.app.ContextImpl.startServiceCommon(ContextImpl.java:1870)
                                                                                                    	at android.app.ContextImpl.startService(ContextImpl.java:1826)
                                                                                                    	at android.content.ContextWrapper.startService(ContextWrapper.java:776)
                                                                                                    	at android.content.ContextWrapper.startService(ContextWrapper.java:776)
                                                                                                    	at com.android.gallery3d.app.PackagesMonitor.onReceive(PackagesMonitor.java:40)
                                                                                                    	at android.app.ActivityThread.handleReceiver(ActivityThread.java:4375)
                                                                                                    	at android.app.ActivityThread.access$1600(ActivityThread.java:256) 
                                                                                                    	at android.app.ActivityThread$H.handleMessage(ActivityThread.java:2102) 
                                                                                                    	at android.os.Handler.dispatchMessage(Handler.java:106) 
                                                                                                    	at android.os.Looper.loopOnce(Looper.java:201) 
                                                                                                    	at android.os.Looper.loop(Looper.java:288) 
                                                                                                    	at android.app.ActivityThread.main(ActivityThread.java:7870) 
                                                                                                    	at java.lang.reflect.Method.invoke(Native Method) 
                                                                                                    	at com.android.internal.os.RuntimeInit$MethodAndArgsCaller.run(RuntimeInit.java:548) 
                                                                                                    	at com.android.internal.os.ZygoteInit.main(ZygoteInit.java:1003) 
--------- beginning of main
2026-03-26 15:17:34.386  1246-1636  NearbyConnections       com.google.android.gms               E  Missing required permissions, aborting call to startAdvertising() for endpointInfo [ 0x43 0x6c 0x61 0x73 0x73 0x57 0x65 0x61 0x76 0x65 0x2d 0x42 0x72 0x69 0x64 0x67 0x65 ] and serviceId com.classweave.bridge [CONTEXT service_id=54 ]
2026-03-26 16:42:57.335  5461-5461  Zygote                  com.classweave.bridge                I  seccomp disabled by setenforce 0
2026-03-26 16:42:57.337  5461-5461  assweave.bridg          com.classweave.bridge                I  Late-enabling -Xcheck:jni
2026-03-26 16:42:57.364  5461-5461  re-initialized>         com.classweave.bridge                W  type=1400 audit(0.0:18643): avc: granted { execute } for path="/data/data/com.classweave.bridge/code_cache/startup_agents/a82ed9e3-agent.so" dev="dm-7" ino=7413 scontext=u:r:untrusted_app:s0:c88,c256,c512,c768 tcontext=u:object_r:app_data_file:s0:c88,c256,c512,c768 tclass=file app=com.classweave.bridge
2026-03-26 16:42:57.374  5461-5461  assweave.bridg          com.classweave.bridge                W  DexFile /data/data/com.classweave.bridge/code_cache/.studio/instruments-2fd5708c.jar is in boot class path but is not in a known location
2026-03-26 16:42:57.573  5461-5461  assweave.bridg          com.classweave.bridge                W  Redefining intrinsic method java.lang.Thread java.lang.Thread.currentThread(). This may cause the unexpected use of the original definition of java.lang.Thread java.lang.Thread.currentThread()in methods that have already been compiled.
2026-03-26 16:42:57.573  5461-5461  assweave.bridg          com.classweave.bridge                W  Redefining intrinsic method boolean java.lang.Thread.interrupted(). This may cause the unexpected use of the original definition of boolean java.lang.Thread.interrupted()in methods that have already been compiled.
2026-03-26 16:42:57.735  5461-5461  Compatibil...geReporter com.classweave.bridge                D  Compat change id reported: 171979766; UID 10088; state: ENABLED
2026-03-26 16:42:58.011  5461-5461  GraphicsEnvironment     com.classweave.bridge                V  ANGLE Developer option for 'com.classweave.bridge' set to: 'default'
2026-03-26 16:42:58.011  5461-5461  GraphicsEnvironment     com.classweave.bridge                V  ANGLE GameManagerService for com.classweave.bridge: false
2026-03-26 16:42:58.011  5461-5461  GraphicsEnvironment     com.classweave.bridge                V  Neither updatable production driver nor prerelease driver is supported.
2026-03-26 16:42:58.014  5461-5461  NetworkSecurityConfig   com.classweave.bridge                D  No Network Security Config specified, using platform default
2026-03-26 16:42:58.014  5461-5461  NetworkSecurityConfig   com.classweave.bridge                D  No Network Security Config specified, using platform default
2026-03-26 16:42:58.394  5461-5461  RenderThread            com.classweave.bridge                I  type=1400 audit(0.0:18644): avc: denied { open } for path="/dev/__properties__/u:object_r:vendor_default_prop:s0" dev="tmpfs" ino=281 scontext=u:r:untrusted_app:s0:c88,c256,c512,c768 tcontext=u:object_r:vendor_default_prop:s0 tclass=file permissive=1 app=com.classweave.bridge
2026-03-26 16:42:58.394  5461-5461  RenderThread            com.classweave.bridge                I  type=1400 audit(0.0:18645): avc: denied { getattr } for path="/dev/__properties__/u:object_r:vendor_default_prop:s0" dev="tmpfs" ino=281 scontext=u:r:untrusted_app:s0:c88,c256,c512,c768 tcontext=u:object_r:vendor_default_prop:s0 tclass=file permissive=1 app=com.classweave.bridge
2026-03-26 16:42:58.394  5461-5461  RenderThread            com.classweave.bridge                I  type=1400 audit(0.0:18646): avc: denied { map } for path="/dev/__properties__/u:object_r:vendor_default_prop:s0" dev="tmpfs" ino=281 scontext=u:r:untrusted_app:s0:c88,c256,c512,c768 tcontext=u:object_r:vendor_default_prop:s0 tclass=file permissive=1 app=com.classweave.bridge
2026-03-26 16:42:58.397  5461-5478  mali_so                 com.classweave.bridge                I  [File] : hardware/arm/maliT760/driver/product/base/src/mali_base_kbase.c; [Line] : 1392; [Func] : base_context_deal_with_version_affairs_rk_ext;
                                                                                                    arm_release_ver of this mali_so is 'g18p0-01eac0', rk_so_ver is '2 '.
2026-03-26 16:42:58.397  5461-5478  mali_so                 com.classweave.bridge                I  [File] : hardware/arm/maliT760/driver/product/base/src/mali_base_kbase.c; [Line] : 1408; [Func] : base_context_deal_with_version_affairs_rk_ext;
                                                                                                    arm_release_vers are match. to set the full mali_ver 'g18p0-01eac0-2' as value of 'sys.gmali.version'.
2026-03-26 16:42:58.394  5461-5461  RenderThread            com.classweave.bridge                I  type=1400 audit(0.0:18647): avc: denied { write } for name="property_service" dev="tmpfs" ino=312 scontext=u:r:untrusted_app:s0:c88,c256,c512,c768 tcontext=u:object_r:property_socket:s0 tclass=sock_file permissive=1 app=com.classweave.bridge
2026-03-26 16:42:58.394  5461-5461  RenderThread            com.classweave.bridge                I  type=1400 audit(0.0:18648): avc: denied { connectto } for path="/dev/socket/property_service" scontext=u:r:untrusted_app:s0:c88,c256,c512,c768 tcontext=u:r:init:s0 tclass=unix_stream_socket permissive=1 app=com.classweave.bridge
2026-03-26 16:42:59.381  5461-5473  System                  com.classweave.bridge                W  A resource failed to call close. 
2026-03-26 16:43:00.003  5461-5461  assweave.bridg          com.classweave.bridge                W  Class androidx.compose.runtime.snapshots.SnapshotStateList failed lock verification and will run slower.
                                                                                                    Common causes for lock verification issues are non-optimized dex code
                                                                                                    and incorrect proguard optimizations.
2026-03-26 16:43:03.399  5461-5492  ProfileInstaller        com.classweave.bridge                D  Installing profile for com.classweave.bridge
2026-03-26 16:43:11.244  5461-5461  ClassWeaveBridge:NEARBY com.classweave.bridge                D  Capability check:
                                                                                                    GMS: OK (v212418046)
                                                                                                    Bluetooth: ON
                                                                                                    Wi-Fi: OFF (Wi-Fi Direct OK)
                                                                                                    Location: OFF
                                                                                                    Permissions: ALL GRANTED
                                                                                                    Nearby: NOT READY
2026-03-26 16:43:16.903  5461-5461  ClassWeaveBridge:NEARBY com.classweave.bridge                D  Cannot advertise:
                                                                                                    GMS: OK (v212418046)
                                                                                                    Bluetooth: ON
                                                                                                    Wi-Fi: OFF (Wi-Fi Direct OK)
                                                                                                    Location: OFF
                                                                                                    Permissions: ALL GRANTED
                                                                                                    Nearby: NOT READY
2026-03-26 16:43:16.903  5461-5461  ClassWeaveBridge:BRIDGE com.classweave.bridge                D  Bridge started
2026-03-26 16:43:16.908  5461-5500  ClassWeaveBridge:USB    com.classweave.bridge                D  Connection failed: failed to connect to /127.0.0.1 (port 9000) from /127.0.0.1 (port 48128) after 5000ms: isConnected failed: ECONNREFUSED (Connection refused)
2026-03-26 16:43:16.908  5461-5500  ClassWeaveBridge:USB    com.classweave.bridge                D  Reconnecting in 1000ms...
2026-03-26 16:43:16.953  5461-5461  ClassWeave...ge:SESSION com.classweave.bridge                D  USB disconnected, session reset
2026-03-26 16:43:17.916  5461-5500  ClassWeaveBridge:USB    com.classweave.bridge                D  Connection failed: failed to connect to /127.0.0.1 (port 9000) from /127.0.0.1 (port 48134) after 5000ms: isConnected failed: ECONNREFUSED (Connection refused)
2026-03-26 16:43:17.916  5461-5500  ClassWeaveBridge:USB    com.classweave.bridge                D  Reconnecting in 2000ms...
2026-03-26 16:43:19.923  5461-5500  ClassWeaveBridge:USB    com.classweave.bridge                D  Connection failed: failed to connect to /127.0.0.1 (port 9000) from /127.0.0.1 (port 48148) after 5000ms: isConnected failed: ECONNREFUSED (Connection refused)
2026-03-26 16:43:19.923  5461-5500  ClassWeaveBridge:USB    com.classweave.bridge                D  Reconnecting in 4000ms...
2026-03-26 16:43:23.931  5461-5500  ClassWeaveBridge:USB    com.classweave.bridge                D  Connection failed: failed to connect to /127.0.0.1 (port 9000) from /127.0.0.1 (port 38228) after 5000ms: isConnected failed: ECONNREFUSED (Connection refused)
2026-03-26 16:43:23.931  5461-5500  ClassWeaveBridge:USB    com.classweave.bridge                D  Reconnecting in 8000ms...
2026-03-26 16:43:31.935  5461-5500  ClassWeaveBridge:USB    com.classweave.bridge                D  Connection failed: failed to connect to /127.0.0.1 (port 9000) from /127.0.0.1 (port 41918) after 5000ms: isConnected failed: ECONNREFUSED (Connection refused)
2026-03-26 16:43:31.936  5461-5500  ClassWeaveBridge:USB    com.classweave.bridge                D  Reconnecting in 16000ms...
2026-03-26 16:43:47.941  5461-5500  ClassWeaveBridge:USB    com.classweave.bridge                D  Connection failed: failed to connect to /127.0.0.1 (port 9000) from /127.0.0.1 (port 56094) after 5000ms: isConnected failed: ECONNREFUSED (Connection refused)
2026-03-26 16:43:47.941  5461-5500  ClassWeaveBridge:USB    com.classweave.bridge                D  Reconnecting in 30000ms...
2026-03-26 16:44:13.767  5461-5461  ClassWeaveBridge:NEARBY com.classweave.bridge                D  NearbyHub stopped
2026-03-26 16:44:13.772  5461-5461  ClassWeaveBridge:BRIDGE com.classweave.bridge                D  Bridge stopped
2026-03-26 16:44:15.972  5461-5461  ClassWeaveBridge:NEARBY com.classweave.bridge                D  Cannot advertise:
                                                                                                    GMS: OK (v212418046)
                                                                                                    Bluetooth: ON
                                                                                                    Wi-Fi: OFF (Wi-Fi Direct OK)
                                                                                                    Location: OFF
                                                                                                    Permissions: ALL GRANTED
                                                                                                    Nearby: NOT READY
2026-03-26 16:44:15.972  5461-5500  ClassWeaveBridge:USB    com.classweave.bridge                D  Connected to 127.0.0.1:9000
2026-03-26 16:44:15.972  5461-5461  ClassWeaveBridge:BRIDGE com.classweave.bridge                D  Bridge started
2026-03-26 16:44:16.004  5461-5461  ClassWeave...ge:SESSION com.classweave.bridge                D  USB connected, sending session.hello
2026-03-26 16:44:16.045  5461-5461  ClassWeaveBridge:USB    com.classweave.bridge                D  TX → SYSTEM.session.hello [419a2456]
2026-03-26 16:44:16.068  5461-5500  ClassWeaveBridge:USB    com.classweave.bridge                D  RX ← SYSTEM.session.welcome [95472064]
2026-03-26 16:44:16.073  5461-5500  ClassWeaveBridge:USB    com.classweave.bridge                D  RX ← SYSTEM.presence.update [45DDFD9B]
2026-03-26 16:44:16.080  5461-5461  ClassWeave...ge:SESSION com.classweave.bridge                D  Session active: sess_20260326_001
2026-03-26 16:44:16.080  5461-5461  ClassWeaveBridge:FWD    com.classweave.bridge                D  ↓ Broadcast SYSTEM.presence.update → 0 android clients
2026-03-26 16:44:31.100  5461-5461  ClassWeaveBridge:USB    com.classweave.bridge                D  TX → SYSTEM.heartbeat.ping [e7cf5d08]
2026-03-26 16:44:31.108  5461-5500  ClassWeaveBridge:USB    com.classweave.bridge                D  RX ← SYSTEM.heartbeat.pong [A0EF8A28]
2026-03-26 16:44:31.110  5461-5461  ClassWeave...ge:SESSION com.classweave.bridge                D  Heartbeat pong received
2026-03-26 16:44:37.722  5461-5500  ClassWeaveBridge:USB    com.classweave.bridge                D  Reconnecting in 1000ms...
2026-03-26 16:44:37.723  5461-5461  ClassWeave...ge:SESSION com.classweave.bridge                D  USB disconnected, session reset
2026-03-26 16:44:38.726  5461-5500  ClassWeaveBridge:USB    com.classweave.bridge                D  Connection failed: failed to connect to /127.0.0.1 (port 9000) from /127.0.0.1 (port 37120) after 5000ms: isConnected failed: ECONNREFUSED (Connection refused)
2026-03-26 16:44:38.726  5461-5500  ClassWeaveBridge:USB    com.classweave.bridge                D  Reconnecting in 2000ms...
2026-03-26 16:44:40.734  5461-5500  ClassWeaveBridge:USB    com.classweave.bridge                D  Connection failed: failed to connect to /127.0.0.1 (port 9000) from /127.0.0.1 (port 36552) after 5000ms: isConnected failed: ECONNREFUSED (Connection refused)
2026-03-26 16:44:40.735  5461-5500  ClassWeaveBridge:USB    com.classweave.bridge                D  Reconnecting in 4000ms...
2026-03-26 16:44:44.743  5461-5500  ClassWeaveBridge:USB    com.classweave.bridge                D  Connection failed: failed to connect to /127.0.0.1 (port 9000) from /127.0.0.1 (port 36566) after 5000ms: isConnected failed: ECONNREFUSED (Connection refused)
2026-03-26 16:44:44.744  5461-5500  ClassWeaveBridge:USB    com.classweave.bridge                D  Reconnecting in 8000ms...
2026-03-26 16:44:52.751  5461-5500  ClassWeaveBridge:USB    com.classweave.bridge                D  Connected to 127.0.0.1:9000
2026-03-26 16:44:52.752  5461-5461  ClassWeave...ge:SESSION com.classweave.bridge                D  USB connected, sending session.hello
2026-03-26 16:44:52.756  5461-5461  ClassWeaveBridge:USB    com.classweave.bridge                D  TX → SYSTEM.session.hello [65564f3c]
2026-03-26 16:44:52.789  5461-5500  ClassWeaveBridge:USB    com.classweave.bridge                D  RX ← SYSTEM.session.welcome [460017B4]
2026-03-26 16:44:52.791  5461-5500  ClassWeaveBridge:USB    com.classweave.bridge                D  RX ← SYSTEM.presence.update [F5015421]
2026-03-26 16:44:52.811  5461-5461  ClassWeave...ge:SESSION com.classweave.bridge                D  Session active: sess_20260326_001
2026-03-26 16:44:52.812  5461-5461  ClassWeaveBridge:FWD    com.classweave.bridge                D  ↓ Broadcast SYSTEM.presence.update → 0 android clients
2026-03-26 16:44:52.863  5461-5470  assweave.bridg          com.classweave.bridge                I  Compiler allocated 4509KB to compile void com.classweave.bridge.ui.MainScreenKt$MainContent$1.invoke(androidx.compose.runtime.Composer, int)
2026-03-26 16:45:07.842  5461-5461  ClassWeaveBridge:USB    com.classweave.bridge                D  TX → SYSTEM.heartbeat.ping [72f3abdd]
2026-03-26 16:45:07.845  5461-5500  ClassWeaveBridge:USB    com.classweave.bridge                D  RX ← SYSTEM.heartbeat.pong [E3FD3E07]
2026-03-26 16:45:07.846  5461-5461  ClassWeave...ge:SESSION com.classweave.bridge                D  Heartbeat pong received
2026-03-26 16:45:22.848  5461-5461  ClassWeaveBridge:USB    com.classweave.bridge                D  TX → SYSTEM.bridge.status [2bb9c280]
2026-03-26 16:45:22.849  5461-5461  ClassWeaveBridge:USB    com.classweave.bridge                D  TX → SYSTEM.heartbeat.ping [89142185]
2026-03-26 16:45:22.902  5461-5500  ClassWeaveBridge:USB    com.classweave.bridge                D  RX ← SYSTEM.heartbeat.pong [8716FDC0]
2026-03-26 16:45:22.925  5461-5461  ClassWeave...ge:SESSION com.classweave.bridge                D  Heartbeat pong received
2026-03-26 16:45:37.870  5461-5461  ClassWeaveBridge:USB    com.classweave.bridge                D  TX → SYSTEM.heartbeat.ping [b5369a50]
2026-03-26 16:45:37.881  5461-5500  ClassWeaveBridge:USB    com.classweave.bridge                D  RX ← SYSTEM.heartbeat.pong [6AB84C37]
2026-03-26 16:45:37.883  5461-5461  ClassWeave...ge:SESSION com.classweave.bridge                D  Heartbeat pong received
2026-03-26 16:45:52.871  5461-5461  ClassWeaveBridge:USB    com.classweave.bridge                D  TX → SYSTEM.bridge.status [4bb1c14c]
2026-03-26 16:45:52.873  5461-5461  ClassWeaveBridge:USB    com.classweave.bridge                D  TX → SYSTEM.heartbeat.ping [ca1f4ea7]
2026-03-26 16:45:52.918  5461-5500  ClassWeaveBridge:USB    com.classweave.bridge                D  RX ← SYSTEM.heartbeat.pong [47B07431]
2026-03-26 16:45:52.945  5461-5461  ClassWeave...ge:SESSION com.classweave.bridge                D  Heartbeat pong received
2026-03-26 16:46:07.893  5461-5461  ClassWeaveBridge:USB    com.classweave.bridge                D  TX → SYSTEM.heartbeat.ping [babeca49]
2026-03-26 16:46:07.900  5461-5500  ClassWeaveBridge:USB    com.classweave.bridge                D  RX ← SYSTEM.heartbeat.pong [54CF0FFE]
2026-03-26 16:46:07.908  5461-5461  ClassWeave...ge:SESSION com.classweave.bridge                D  Heartbeat pong received
2026-03-26 16:46:22.894  5461-5461  ClassWeaveBridge:USB    com.classweave.bridge                D  TX → SYSTEM.bridge.status [d3239c03]
2026-03-26 16:46:22.897  5461-5461  ClassWeaveBridge:USB    com.classweave.bridge                D  TX → SYSTEM.heartbeat.ping [40c84a60]
2026-03-26 16:46:22.941  5461-5500  ClassWeaveBridge:USB    com.classweave.bridge                D  RX ← SYSTEM.heartbeat.pong [78965E5C]
2026-03-26 16:46:22.962  5461-5461  ClassWeave...ge:SESSION com.classweave.bridge                D  Heartbeat pong received
2026-03-26 16:46:37.918  5461-5461  ClassWeaveBridge:USB    com.classweave.bridge                D  TX → SYSTEM.heartbeat.ping [8debb084]
2026-03-26 16:46:37.924  5461-5500  ClassWeaveBridge:USB    com.classweave.bridge                D  RX ← SYSTEM.heartbeat.pong [40707F37]
2026-03-26 16:46:37.925  5461-5461  ClassWeave...ge:SESSION com.classweave.bridge                D  Heartbeat pong received
2026-03-26 16:46:52.917  5461-5461  ClassWeaveBridge:USB    com.classweave.bridge                D  TX → SYSTEM.bridge.status [b8ed8822]
2026-03-26 16:46:52.923  5461-5461  ClassWeaveBridge:USB    com.classweave.bridge                D  TX → SYSTEM.heartbeat.ping [a667838f]
2026-03-26 16:46:52.978  5461-5500  ClassWeaveBridge:USB    com.classweave.bridge                D  RX ← SYSTEM.heartbeat.pong [3B4B4529]
2026-03-26 16:46:53.003  5461-5461  ClassWeave...ge:SESSION com.classweave.bridge                D  Heartbeat pong received
2026-03-26 16:47:07.943  5461-5461  ClassWeaveBridge:USB    com.classweave.bridge                D  TX → SYSTEM.heartbeat.ping [90345544]
2026-03-26 16:47:07.948  5461-5500  ClassWeaveBridge:USB    com.classweave.bridge                D  RX ← SYSTEM.heartbeat.pong [8B3F9A4C]
2026-03-26 16:47:07.949  5461-5461  ClassWeave...ge:SESSION com.classweave.bridge                D  Heartbeat pong received
2026-03-26 16:47:22.927  5461-5461  ClassWeaveBridge:USB    com.classweave.bridge                D  TX → SYSTEM.bridge.status [ec588b8c]
2026-03-26 16:47:22.960  5461-5461  ClassWeaveBridge:USB    com.classweave.bridge                D  TX → SYSTEM.heartbeat.ping [2b6e5ab9]
2026-03-26 16:47:22.992  5461-5500  ClassWeaveBridge:USB    com.classweave.bridge                D  RX ← SYSTEM.heartbeat.pong [A790D32A]
2026-03-26 16:47:23.014  5461-5461  ClassWeave...ge:SESSION com.classweave.bridge                D  Heartbeat pong received
2026-03-26 16:47:37.979  5461-5461  ClassWeaveBridge:USB    com.classweave.bridge                D  TX → SYSTEM.heartbeat.ping [f30fb8bb]
2026-03-26 16:47:37.985  5461-5500  ClassWeaveBridge:USB    com.classweave.bridge                D  RX ← SYSTEM.heartbeat.pong [7E0CF88A]
2026-03-26 16:47:38.007  5461-5461  ClassWeave...ge:SESSION com.classweave.bridge                D  Heartbeat pong received
2026-03-26 16:47:52.950  5461-5461  ClassWeaveBridge:USB    com.classweave.bridge                D  TX → SYSTEM.bridge.status [d3c496eb]
2026-03-26 16:47:52.990  5461-5461  ClassWeaveBridge:USB    com.classweave.bridge                D  TX → SYSTEM.heartbeat.ping [3fbfc42a]
2026-03-26 16:47:52.998  5461-5500  ClassWeaveBridge:USB    com.classweave.bridge                D  RX ← SYSTEM.heartbeat.pong [0E4B8C04]
2026-03-26 16:47:52.998  5461-5461  ClassWeave...ge:SESSION com.classweave.bridge                D  Heartbeat pong received
2026-03-26 16:48:08.010  5461-5461  ClassWeaveBridge:USB    com.classweave.bridge                D  TX → SYSTEM.heartbeat.ping [63011a6c]
2026-03-26 16:48:08.015  5461-5500  ClassWeaveBridge:USB    com.classweave.bridge                D  RX ← SYSTEM.heartbeat.pong [EBB263D9]
2026-03-26 16:48:08.026  5461-5461  ClassWeave...ge:SESSION com.classweave.bridge                D  Heartbeat pong received
2026-03-26 16:48:22.973  5461-5461  ClassWeaveBridge:USB    com.classweave.bridge                D  TX → SYSTEM.bridge.status [e34d9b11]
2026-03-26 16:48:23.035  5461-5500  ClassWeaveBridge:USB    com.classweave.bridge                D  RX ← SYSTEM.heartbeat.pong [EB96526D]
2026-03-26 16:48:23.042  5461-5461  ClassWeaveBridge:USB    com.classweave.bridge                D  TX → SYSTEM.heartbeat.ping [b1f14878]
2026-03-26 16:48:23.051  5461-5461  ClassWeave...ge:SESSION com.classweave.bridge                D  Heartbeat pong received
2026-03-26 16:48:38.063  5461-5461  ClassWeaveBridge:USB    com.classweave.bridge                D  TX → SYSTEM.heartbeat.ping [4e95df66]
2026-03-26 16:48:38.071  5461-5500  ClassWeaveBridge:USB    com.classweave.bridge                D  RX ← SYSTEM.heartbeat.pong [BA9119BD]
2026-03-26 16:48:38.084  5461-5461  ClassWeave...ge:SESSION com.classweave.bridge                D  Heartbeat pong received
2026-03-26 16:48:52.995  5461-5461  ClassWeaveBridge:USB    com.classweave.bridge                D  TX → SYSTEM.bridge.status [3c12024d]
2026-03-26 16:48:53.074  5461-5461  ClassWeaveBridge:USB    com.classweave.bridge                D  TX → SYSTEM.heartbeat.ping [8d2b5229]
2026-03-26 16:48:53.080  5461-5500  ClassWeaveBridge:USB    com.classweave.bridge                D  RX ← SYSTEM.heartbeat.pong [7E016776]
2026-03-26 16:48:53.081  5461-5461  ClassWeave...ge:SESSION com.classweave.bridge                D  Heartbeat pong received
2026-03-26 16:49:08.095  5461-5461  ClassWeaveBridge:USB    com.classweave.bridge                D  TX → SYSTEM.heartbeat.ping [e0bb9341]
2026-03-26 16:49:08.103  5461-5500  ClassWeaveBridge:USB    com.classweave.bridge                D  RX ← SYSTEM.heartbeat.pong [A6D30FB4]
2026-03-26 16:49:08.116  5461-5461  ClassWeave...ge:SESSION com.classweave.bridge                D  Heartbeat pong received
2026-03-26 16:49:23.001  5461-5461  ClassWeaveBridge:USB    com.classweave.bridge                D  TX → SYSTEM.bridge.status [ff09ea40]
2026-03-26 16:49:23.099  5461-5461  ClassWeaveBridge:USB    com.classweave.bridge                D  TX → SYSTEM.heartbeat.ping [21e6d4e0]
2026-03-26 16:49:23.103  5461-5500  ClassWeaveBridge:USB    com.classweave.bridge                D  RX ← SYSTEM.heartbeat.pong [D6DC270D]
2026-03-26 16:49:23.104  5461-5461  ClassWeave...ge:SESSION com.classweave.bridge                D  Heartbeat pong received
2026-03-26 16:49:38.119  5461-5461  ClassWeaveBridge:USB    com.classweave.bridge                D  TX → SYSTEM.heartbeat.ping [570eba89]
2026-03-26 16:49:38.127  5461-5500  ClassWeaveBridge:USB    com.classweave.bridge                D  RX ← SYSTEM.heartbeat.pong [509F3507]
2026-03-26 16:49:38.129  5461-5461  ClassWeave...ge:SESSION com.classweave.bridge                D  Heartbeat pong received
2026-03-26 16:49:53.023  5461-5461  ClassWeaveBridge:USB    com.classweave.bridge                D  TX → SYSTEM.bridge.status [06fe4999]
2026-03-26 16:49:53.124  5461-5461  ClassWeaveBridge:USB    com.classweave.bridge                D  TX → SYSTEM.heartbeat.ping [5a88715d]
2026-03-26 16:49:53.129  5461-5500  ClassWeaveBridge:USB    com.classweave.bridge                D  RX ← SYSTEM.heartbeat.pong [19AEC462]
2026-03-26 16:49:53.131  5461-5461  ClassWeave...ge:SESSION com.classweave.bridge                D  Heartbeat pong received
2026-03-26 16:50:08.144  5461-5461  ClassWeaveBridge:USB    com.classweave.bridge                D  TX → SYSTEM.heartbeat.ping [10f05e69]
2026-03-26 16:50:08.154  5461-5500  ClassWeaveBridge:USB    com.classweave.bridge                D  RX ← SYSTEM.heartbeat.pong [5C9D316F]
2026-03-26 16:50:08.165  5461-5461  ClassWeave...ge:SESSION com.classweave.bridge                D  Heartbeat pong received
2026-03-26 16:50:23.045  5461-5461  ClassWeaveBridge:USB    com.classweave.bridge                D  TX → SYSTEM.bridge.status [246121e4]
2026-03-26 16:50:23.148  5461-5461  ClassWeaveBridge:USB    com.classweave.bridge                D  TX → SYSTEM.heartbeat.ping [cf759283]
2026-03-26 16:50:23.152  5461-5500  ClassWeaveBridge:USB    com.classweave.bridge                D  RX ← SYSTEM.heartbeat.pong [1977B59C]
2026-03-26 16:50:23.152  5461-5461  ClassWeave...ge:SESSION com.classweave.bridge                D  Heartbeat pong received
2026-03-26 16:50:38.169  5461-5461  ClassWeaveBridge:USB    com.classweave.bridge                D  TX → SYSTEM.heartbeat.ping [18a9c697]
2026-03-26 16:50:38.175  5461-5500  ClassWeaveBridge:USB    com.classweave.bridge                D  RX ← SYSTEM.heartbeat.pong [63419A0A]
2026-03-26 16:50:38.177  5461-5461  ClassWeave...ge:SESSION com.classweave.bridge                D  Heartbeat pong received
2026-03-26 16:50:53.068  5461-5461  ClassWeaveBridge:USB    com.classweave.bridge                D  TX → SYSTEM.bridge.status [53369960]
2026-03-26 16:50:53.172  5461-5461  ClassWeaveBridge:USB    com.classweave.bridge                D  TX → SYSTEM.heartbeat.ping [25146795]
2026-03-26 16:50:53.177  5461-5500  ClassWeaveBridge:USB    com.classweave.bridge                D  RX ← SYSTEM.heartbeat.pong [0BDDF866]
2026-03-26 16:50:53.178  5461-5461  ClassWeave...ge:SESSION com.classweave.bridge                D  Heartbeat pong received
2026-03-26 16:51:08.192  5461-5461  ClassWeaveBridge:USB    com.classweave.bridge                D  TX → SYSTEM.heartbeat.ping [40d686eb]
2026-03-26 16:51:08.201  5461-5500  ClassWeaveBridge:USB    com.classweave.bridge                D  RX ← SYSTEM.heartbeat.pong [A873E8B7]
2026-03-26 16:51:08.216  5461-5461  ClassWeave...ge:SESSION com.classweave.bridge                D  Heartbeat pong received
2026-03-26 16:51:23.090  5461-5461  ClassWeaveBridge:USB    com.classweave.bridge                D  TX → SYSTEM.bridge.status [41c7614b]
2026-03-26 16:51:23.197  5461-5461  ClassWeaveBridge:USB    com.classweave.bridge                D  TX → SYSTEM.heartbeat.ping [99ba4c0e]
2026-03-26 16:51:23.203  5461-5500  ClassWeaveBridge:USB    com.classweave.bridge                D  RX ← SYSTEM.heartbeat.pong [5F1396CD]
2026-03-26 16:51:23.216  5461-5461  ClassWeave...ge:SESSION com.classweave.bridge                D  Heartbeat pong received
2026-03-26 16:51:38.217  5461-5461  ClassWeaveBridge:USB    com.classweave.bridge                D  TX → SYSTEM.heartbeat.ping [9b54d162]
2026-03-26 16:51:38.223  5461-5500  ClassWeaveBridge:USB    com.classweave.bridge                D  RX ← SYSTEM.heartbeat.pong [6C4A4CEE]
2026-03-26 16:51:38.226  5461-5461  ClassWeave...ge:SESSION com.classweave.bridge                D  Heartbeat pong received
2026-03-26 16:51:53.113  5461-5461  ClassWeaveBridge:USB    com.classweave.bridge                D  TX → SYSTEM.bridge.status [7c1f610a]
2026-03-26 16:51:53.222  5461-5461  ClassWeaveBridge:USB    com.classweave.bridge                D  TX → SYSTEM.heartbeat.ping [e8218c4c]
2026-03-26 16:51:53.226  5461-5500  ClassWeaveBridge:USB    com.classweave.bridge                D  RX ← SYSTEM.heartbeat.pong [27DC2CA4]
2026-03-26 16:51:53.227  5461-5461  ClassWeave...ge:SESSION com.classweave.bridge                D  Heartbeat pong received
2026-03-26 16:52:08.243  5461-5461  ClassWeaveBridge:USB    com.classweave.bridge                D  TX → SYSTEM.heartbeat.ping [e7074b64]
2026-03-26 16:52:08.251  5461-5500  ClassWeaveBridge:USB    com.classweave.bridge                D  RX ← SYSTEM.heartbeat.pong [D04A282C]
2026-03-26 16:52:08.263  5461-5461  ClassWeave...ge:SESSION com.classweave.bridge                D  Heartbeat pong received
2026-03-26 16:52:23.135  5461-5461  ClassWeaveBridge:USB    com.classweave.bridge                D  TX → SYSTEM.bridge.status [fa3540bb]
2026-03-26 16:52:23.247  5461-5461  ClassWeaveBridge:USB    com.classweave.bridge                D  TX → SYSTEM.heartbeat.ping [85df2790]
2026-03-26 16:52:23.249  5461-5500  ClassWeaveBridge:USB    com.classweave.bridge                D  RX ← SYSTEM.heartbeat.pong [DDFB658D]
2026-03-26 16:52:23.259  5461-5461  ClassWeave...ge:SESSION com.classweave.bridge                D  Heartbeat pong received
2026-03-26 16:52:38.267  5461-5461  ClassWeaveBridge:USB    com.classweave.bridge                D  TX → SYSTEM.heartbeat.ping [399f6736]
2026-03-26 16:52:38.275  5461-5500  ClassWeaveBridge:USB    com.classweave.bridge                D  RX ← SYSTEM.heartbeat.pong [52ECDFB2]
2026-03-26 16:52:38.277  5461-5461  ClassWeave...ge:SESSION com.classweave.bridge                D  Heartbeat pong received
2026-03-26 16:52:53.158  5461-5461  ClassWeaveBridge:USB    com.classweave.bridge                D  TX → SYSTEM.bridge.status [68a19a1b]
2026-03-26 16:52:53.272  5461-5461  ClassWeaveBridge:USB    com.classweave.bridge                D  TX → SYSTEM.heartbeat.ping [fe78c069]
2026-03-26 16:52:53.275  5461-5500  ClassWeaveBridge:USB    com.classweave.bridge                D  RX ← SYSTEM.heartbeat.pong [48B82C34]
2026-03-26 16:52:53.276  5461-5461  ClassWeave...ge:SESSION com.classweave.bridge                D  Heartbeat pong received
2026-03-26 16:53:08.293  5461-5461  ClassWeaveBridge:USB    com.classweave.bridge                D  TX → SYSTEM.heartbeat.ping [49ba03e5]
2026-03-26 16:53:08.298  5461-5500  ClassWeaveBridge:USB    com.classweave.bridge                D  RX ← SYSTEM.heartbeat.pong [5E9B5149]
2026-03-26 16:53:08.311  5461-5461  ClassWeave...ge:SESSION com.classweave.bridge                D  Heartbeat pong received
2026-03-26 16:53:23.181  5461-5461  ClassWeaveBridge:USB    com.classweave.bridge                D  TX → SYSTEM.bridge.status [2a20e941]
2026-03-26 16:53:23.297  5461-5461  ClassWeaveBridge:USB    com.classweave.bridge                D  TX → SYSTEM.heartbeat.ping [0585fe1a]
2026-03-26 16:53:23.300  5461-5500  ClassWeaveBridge:USB    com.classweave.bridge                D  RX ← SYSTEM.heartbeat.pong [23E21916]
2026-03-26 16:53:23.310  5461-5461  ClassWeave...ge:SESSION com.classweave.bridge                D  Heartbeat pong received
2026-03-26 16:53:38.317  5461-5461  ClassWeaveBridge:USB    com.classweave.bridge                D  TX → SYSTEM.heartbeat.ping [478f9c84]
2026-03-26 16:53:38.320  5461-5500  ClassWeaveBridge:USB    com.classweave.bridge                D  RX ← SYSTEM.heartbeat.pong [FE337C98]
2026-03-26 16:53:38.320  5461-5461  ClassWeave...ge:SESSION com.classweave.bridge                D  Heartbeat pong received
2026-03-26 16:53:53.202  5461-5461  ClassWeaveBridge:USB    com.classweave.bridge                D  TX → SYSTEM.bridge.status [d7cc1bef]
2026-03-26 16:53:53.320  5461-5461  ClassWeaveBridge:USB    com.classweave.bridge                D  TX → SYSTEM.heartbeat.ping [518841c5]
2026-03-26 16:53:53.323  5461-5500  ClassWeaveBridge:USB    com.classweave.bridge                D  RX ← SYSTEM.heartbeat.pong [820826BB]
2026-03-26 16:53:53.324  5461-5461  ClassWeave...ge:SESSION com.classweave.bridge                D  Heartbeat pong received
2026-03-26 16:54:08.340  5461-5461  ClassWeaveBridge:USB    com.classweave.bridge                D  TX → SYSTEM.heartbeat.ping [d241b28a]
2026-03-26 16:54:08.346  5461-5500  ClassWeaveBridge:USB    com.classweave.bridge                D  RX ← SYSTEM.heartbeat.pong [80ACFBF5]
2026-03-26 16:54:08.350  5461-5461  ClassWeave...ge:SESSION com.classweave.bridge                D  Heartbeat pong received
2026-03-26 16:54:23.224  5461-5461  ClassWeaveBridge:USB    com.classweave.bridge                D  TX → SYSTEM.bridge.status [e5a1b271]
2026-03-26 16:54:23.343  5461-5461  ClassWeaveBridge:USB    com.classweave.bridge                D  TX → SYSTEM.heartbeat.ping [dad2eef3]
2026-03-26 16:54:23.347  5461-5500  ClassWeaveBridge:USB    com.classweave.bridge                D  RX ← SYSTEM.heartbeat.pong [DCDFF987]
2026-03-26 16:54:23.348  5461-5461  ClassWeave...ge:SESSION com.classweave.bridge                D  Heartbeat pong received
2026-03-26 16:54:38.363  5461-5461  ClassWeaveBridge:USB    com.classweave.bridge                D  TX → SYSTEM.heartbeat.ping [3e15c867]
2026-03-26 16:54:38.375  5461-5500  ClassWeaveBridge:USB    com.classweave.bridge                D  RX ← SYSTEM.heartbeat.pong [97A20E7D]
2026-03-26 16:54:38.378  5461-5461  ClassWeave...ge:SESSION com.classweave.bridge                D  Heartbeat pong received
2026-03-26 16:54:53.246  5461-5461  ClassWeaveBridge:USB    com.classweave.bridge                D  TX → SYSTEM.bridge.status [7350bb53]
2026-03-26 16:54:53.366  5461-5461  ClassWeaveBridge:USB    com.classweave.bridge                D  TX → SYSTEM.heartbeat.ping [f611cc79]
2026-03-26 16:54:53.369  5461-5500  ClassWeaveBridge:USB    com.classweave.bridge                D  RX ← SYSTEM.heartbeat.pong [9308077F]
2026-03-26 16:54:53.370  5461-5461  ClassWeave...ge:SESSION com.classweave.bridge                D  Heartbeat pong received
2026-03-26 16:55:08.387  5461-5461  ClassWeaveBridge:USB    com.classweave.bridge                D  TX → SYSTEM.heartbeat.ping [6b2d5a5e]
2026-03-26 16:55:08.393  5461-5500  ClassWeaveBridge:USB    com.classweave.bridge                D  RX ← SYSTEM.heartbeat.pong [B2BBD548]
2026-03-26 16:55:08.396  5461-5461  ClassWeave...ge:SESSION com.classweave.bridge                D  Heartbeat pong received
2026-03-26 16:55:23.257  5461-5461  ClassWeaveBridge:USB    com.classweave.bridge                D  TX → SYSTEM.bridge.status [fbafd168]
2026-03-26 16:55:23.393  5461-5461  ClassWeaveBridge:USB    com.classweave.bridge                D  TX → SYSTEM.heartbeat.ping [279e832d]
2026-03-26 16:55:23.396  5461-5500  ClassWeaveBridge:USB    com.classweave.bridge                D  RX ← SYSTEM.heartbeat.pong [E821909F]
2026-03-26 16:55:23.397  5461-5461  ClassWeave...ge:SESSION com.classweave.bridge                D  Heartbeat pong received
2026-03-26 16:55:38.414  5461-5461  ClassWeaveBridge:USB    com.classweave.bridge                D  TX → SYSTEM.heartbeat.ping [b8d7ba1e]
2026-03-26 16:55:38.422  5461-5500  ClassWeaveBridge:USB    com.classweave.bridge                D  RX ← SYSTEM.heartbeat.pong [5955B4BC]
2026-03-26 16:55:38.425  5461-5461  ClassWeave...ge:SESSION com.classweave.bridge                D  Heartbeat pong received
2026-03-26 16:55:53.280  5461-5461  ClassWeaveBridge:USB    com.classweave.bridge                D  TX → SYSTEM.bridge.status [c8e984d0]
2026-03-26 16:55:53.417  5461-5461  ClassWeaveBridge:USB    com.classweave.bridge                D  TX → SYSTEM.heartbeat.ping [e8503f6e]
2026-03-26 16:55:53.422  5461-5500  ClassWeaveBridge:USB    com.classweave.bridge                D  RX ← SYSTEM.heartbeat.pong [B3A34BFA]
2026-03-26 16:55:53.423  5461-5461  ClassWeave...ge:SESSION com.classweave.bridge                D  Heartbeat pong received
2026-03-26 16:56:08.438  5461-5461  ClassWeaveBridge:USB    com.classweave.bridge                D  TX → SYSTEM.heartbeat.ping [d1996e51]
2026-03-26 16:56:08.444  5461-5500  ClassWeaveBridge:USB    com.classweave.bridge                D  RX ← SYSTEM.heartbeat.pong [0BF40F80]
2026-03-26 16:56:08.445  5461-5461  ClassWeave...ge:SESSION com.classweave.bridge                D  Heartbeat pong received
2026-03-26 16:56:23.298  5461-5461  ClassWeaveBridge:USB    com.classweave.bridge                D  TX → SYSTEM.bridge.status [7989efc5]
2026-03-26 16:56:23.442  5461-5461  ClassWeaveBridge:USB    com.classweave.bridge                D  TX → SYSTEM.heartbeat.ping [3cca8120]
2026-03-26 16:56:23.446  5461-5500  ClassWeaveBridge:USB    com.classweave.bridge                D  RX ← SYSTEM.heartbeat.pong [1B89AC2B]
2026-03-26 16:56:23.447  5461-5461  ClassWeave...ge:SESSION com.classweave.bridge                D  Heartbeat pong received
2026-03-26 16:56:38.462  5461-5461  ClassWeaveBridge:USB    com.classweave.bridge                D  TX → SYSTEM.heartbeat.ping [d60c7ae7]
2026-03-26 16:56:38.480  5461-5500  ClassWeaveBridge:USB    com.classweave.bridge                D  RX ← SYSTEM.heartbeat.pong [7D13206B]
2026-03-26 16:56:38.481  5461-5461  ClassWeave...ge:SESSION com.classweave.bridge                D  Heartbeat pong received
2026-03-26 16:56:53.320  5461-5461  ClassWeaveBridge:USB    com.classweave.bridge                D  TX → SYSTEM.bridge.status [ba506666]
2026-03-26 16:56:53.467  5461-5461  ClassWeaveBridge:USB    com.classweave.bridge                D  TX → SYSTEM.heartbeat.ping [d9837c77]
2026-03-26 16:56:53.472  5461-5500  ClassWeaveBridge:USB    com.classweave.bridge                D  RX ← SYSTEM.heartbeat.pong [7D7AD3F1]
2026-03-26 16:56:53.472  5461-5461  ClassWeave...ge:SESSION com.classweave.bridge                D  Heartbeat pong received
2026-03-26 16:57:08.488  5461-5461  ClassWeaveBridge:USB    com.classweave.bridge                D  TX → SYSTEM.heartbeat.ping [57cda465]
2026-03-26 16:57:08.492  5461-5500  ClassWeaveBridge:USB    com.classweave.bridge                D  RX ← SYSTEM.heartbeat.pong [1A4E8EE3]
2026-03-26 16:57:08.493  5461-5461  ClassWeave...ge:SESSION com.classweave.bridge                D  Heartbeat pong received
2026-03-26 16:57:23.342  5461-5461  ClassWeaveBridge:USB    com.classweave.bridge                D  TX → SYSTEM.bridge.status [b805b4e8]
2026-03-26 16:57:23.494  5461-5461  ClassWeaveBridge:USB    com.classweave.bridge                D  TX → SYSTEM.heartbeat.ping [63eb30ea]
2026-03-26 16:57:23.497  5461-5500  ClassWeaveBridge:USB    com.classweave.bridge                D  RX ← SYSTEM.heartbeat.pong [4E31C561]
2026-03-26 16:57:23.499  5461-5461  ClassWeave...ge:SESSION com.classweave.bridge                D  Heartbeat pong received
2026-03-26 16:57:38.514  5461-5461  ClassWeaveBridge:USB    com.classweave.bridge                D  TX → SYSTEM.heartbeat.ping [51272d2f]
2026-03-26 16:57:38.526  5461-5500  ClassWeaveBridge:USB    com.classweave.bridge                D  RX ← SYSTEM.heartbeat.pong [998DEE03]
2026-03-26 16:57:38.529  5461-5461  ClassWeave...ge:SESSION com.classweave.bridge                D  Heartbeat pong received
2026-03-26 16:57:53.364  5461-5461  ClassWeaveBridge:USB    com.classweave.bridge                D  TX → SYSTEM.bridge.status [0922cd94]
2026-03-26 16:57:53.517  5461-5461  ClassWeaveBridge:USB    com.classweave.bridge                D  TX → SYSTEM.heartbeat.ping [ef8f8c5e]
2026-03-26 16:57:53.520  5461-5500  ClassWeaveBridge:USB    com.classweave.bridge                D  RX ← SYSTEM.heartbeat.pong [49E56F7A]
2026-03-26 16:57:53.521  5461-5461  ClassWeave...ge:SESSION com.classweave.bridge                D  Heartbeat pong received
2026-03-26 16:58:08.524  5461-5461  ClassWeaveBridge:USB    com.classweave.bridge                D  TX → SYSTEM.heartbeat.ping [24ce1185]
2026-03-26 16:58:08.529  5461-5500  ClassWeaveBridge:USB    com.classweave.bridge                D  RX ← SYSTEM.heartbeat.pong [76B4EA64]
2026-03-26 16:58:08.530  5461-5461  ClassWeave...ge:SESSION com.classweave.bridge                D  Heartbeat pong received
2026-03-26 16:58:23.382  5461-5461  ClassWeaveBridge:USB    com.classweave.bridge                D  TX → SYSTEM.bridge.status [00b63283]
2026-03-26 16:58:23.527  5461-5461  ClassWeaveBridge:USB    com.classweave.bridge                D  TX → SYSTEM.heartbeat.ping [feddcda3]
2026-03-26 16:58:23.530  5461-5500  ClassWeaveBridge:USB    com.classweave.bridge                D  RX ← SYSTEM.heartbeat.pong [F6CD7B8D]
2026-03-26 16:58:23.531  5461-5461  ClassWeave...ge:SESSION com.classweave.bridge                D  Heartbeat pong received
2026-03-26 16:58:23.615  5461-5461  Choreographer           com.classweave.bridge                W  Frame time is 0.013962 ms in the future!  Check that graphics HAL is generating vsync timestamps using the correct timebase.
2026-03-26 16:58:38.548  5461-5461  ClassWeaveBridge:USB    com.classweave.bridge                D  TX → SYSTEM.heartbeat.ping [ef524d39]
2026-03-26 16:58:38.552  5461-5500  ClassWeaveBridge:USB    com.classweave.bridge                D  RX ← SYSTEM.heartbeat.pong [B1538BC4]
2026-03-26 16:58:38.553  5461-5461  ClassWeave...ge:SESSION com.classweave.bridge                D  Heartbeat pong received
2026-03-26 16:58:53.405  5461-5461  ClassWeaveBridge:USB    com.classweave.bridge                D  TX → SYSTEM.bridge.status [456652b3]
2026-03-26 16:58:53.552  5461-5461  ClassWeaveBridge:USB    com.classweave.bridge                D  TX → SYSTEM.heartbeat.ping [c2c291cd]
2026-03-26 16:58:53.555  5461-5500  ClassWeaveBridge:USB    com.classweave.bridge                D  RX ← SYSTEM.heartbeat.pong [5A4E4E56]
2026-03-26 16:58:53.556  5461-5461  ClassWeave...ge:SESSION com.classweave.bridge                D  Heartbeat pong received
2026-03-26 16:59:08.569  5461-5461  ClassWeaveBridge:USB    com.classweave.bridge                D  TX → SYSTEM.heartbeat.ping [3065eaa8]
2026-03-26 16:59:08.576  5461-5500  ClassWeaveBridge:USB    com.classweave.bridge                D  RX ← SYSTEM.heartbeat.pong [84B5F401]
2026-03-26 16:59:08.577  5461-5461  ClassWeave...ge:SESSION com.classweave.bridge                D  Heartbeat pong received
2026-03-26 16:59:23.427  5461-5461  ClassWeaveBridge:USB    com.classweave.bridge                D  TX → SYSTEM.bridge.status [97363019]
2026-03-26 16:59:23.573  5461-5461  ClassWeaveBridge:USB    com.classweave.bridge                D  TX → SYSTEM.heartbeat.ping [01409d1e]
2026-03-26 16:59:23.576  5461-5500  ClassWeaveBridge:USB    com.classweave.bridge                D  RX ← SYSTEM.heartbeat.pong [96592C63]
2026-03-26 16:59:23.577  5461-5461  ClassWeave...ge:SESSION com.classweave.bridge                D  Heartbeat pong received
2026-03-26 16:59:38.593  5461-5461  ClassWeaveBridge:USB    com.classweave.bridge                D  TX → SYSTEM.heartbeat.ping [68ee47ae]
2026-03-26 16:59:38.600  5461-5500  ClassWeaveBridge:USB    com.classweave.bridge                D  RX ← SYSTEM.heartbeat.pong [32B39189]
2026-03-26 16:59:38.610  5461-5461  ClassWeave...ge:SESSION com.classweave.bridge                D  Heartbeat pong received
2026-03-26 16:59:53.449  5461-5461  ClassWeaveBridge:USB    com.classweave.bridge                D  TX → SYSTEM.bridge.status [2d5130c6]
2026-03-26 16:59:53.598  5461-5461  ClassWeaveBridge:USB    com.classweave.bridge                D  TX → SYSTEM.heartbeat.ping [3ad8a8f9]
2026-03-26 16:59:53.618  5461-5500  ClassWeaveBridge:USB    com.classweave.bridge                D  RX ← SYSTEM.heartbeat.pong [2EE877A1]
2026-03-26 16:59:53.632  5461-5461  ClassWeave...ge:SESSION com.classweave.bridge                D  Heartbeat pong received
2026-03-26 17:00:08.616  5461-5461  ClassWeaveBridge:USB    com.classweave.bridge                D  TX → SYSTEM.heartbeat.ping [c215dd83]
2026-03-26 17:00:08.620  5461-5500  ClassWeaveBridge:USB    com.classweave.bridge                D  RX ← SYSTEM.heartbeat.pong [4363B654]
2026-03-26 17:00:08.621  5461-5461  ClassWeave...ge:SESSION com.classweave.bridge                D  Heartbeat pong received
2026-03-26 17:00:23.468  5461-5461  ClassWeaveBridge:USB    com.classweave.bridge                D  TX → SYSTEM.bridge.status [03ff3a52]
2026-03-26 17:00:23.620  5461-5461  ClassWeaveBridge:USB    com.classweave.bridge                D  TX → SYSTEM.heartbeat.ping [6668fad3]
2026-03-26 17:00:23.624  5461-5500  ClassWeaveBridge:USB    com.classweave.bridge                D  RX ← SYSTEM.heartbeat.pong [58A7FE7E]
2026-03-26 17:00:23.625  5461-5461  ClassWeave...ge:SESSION com.classweave.bridge                D  Heartbeat pong received
2026-03-26 17:00:38.641  5461-5461  ClassWeaveBridge:USB    com.classweave.bridge                D  TX → SYSTEM.heartbeat.ping [dc929eb2]
2026-03-26 17:00:38.645  5461-5500  ClassWeaveBridge:USB    com.classweave.bridge                D  RX ← SYSTEM.heartbeat.pong [76E0CF98]
2026-03-26 17:00:38.646  5461-5461  ClassWeave...ge:SESSION com.classweave.bridge                D  Heartbeat pong received
2026-03-26 17:00:53.487  5461-5461  ClassWeaveBridge:USB    com.classweave.bridge                D  TX → SYSTEM.bridge.status [d46f87b6]
2026-03-26 17:00:53.644  5461-5461  ClassWeaveBridge:USB    com.classweave.bridge                D  TX → SYSTEM.heartbeat.ping [7e650743]
2026-03-26 17:00:53.647  5461-5500  ClassWeaveBridge:USB    com.classweave.bridge                D  RX ← SYSTEM.heartbeat.pong [65381E7F]
2026-03-26 17:00:53.649  5461-5461  ClassWeave...ge:SESSION com.classweave.bridge                D  Heartbeat pong received
2026-03-26 17:01:08.665  5461-5461  ClassWeaveBridge:USB    com.classweave.bridge                D  TX → SYSTEM.heartbeat.ping [6bb60f2d]
2026-03-26 17:01:08.670  5461-5500  ClassWeaveBridge:USB    com.classweave.bridge                D  RX ← SYSTEM.heartbeat.pong [560F16C8]
2026-03-26 17:01:08.671  5461-5461  ClassWeave...ge:SESSION com.classweave.bridge                D  Heartbeat pong received
2026-03-26 17:01:10.164  5723-5723  Zygote                  com.classweave.bridge                I  seccomp disabled by setenforce 0
2026-03-26 17:01:10.166  5723-5723  assweave.bridg          com.classweave.bridge                I  Late-enabling -Xcheck:jni
2026-03-26 17:01:10.194  5723-5723  re-initialized>         com.classweave.bridge                W  type=1400 audit(0.0:21086): avc: granted { execute } for path="/data/data/com.classweave.bridge/code_cache/startup_agents/a82ed9e3-agent.so" dev="dm-7" ino=7413 scontext=u:r:untrusted_app:s0:c88,c256,c512,c768 tcontext=u:object_r:app_data_file:s0:c88,c256,c512,c768 tclass=file app=com.classweave.bridge
2026-03-26 17:01:10.202  5723-5723  assweave.bridg          com.classweave.bridge                W  DexFile /data/data/com.classweave.bridge/code_cache/.studio/instruments-2fd5708c.jar is in boot class path but is not in a known location
2026-03-26 17:01:10.207  5723-5723  assweave.bridg          com.classweave.bridge                W  Redefining intrinsic method java.lang.Thread java.lang.Thread.currentThread(). This may cause the unexpected use of the original definition of java.lang.Thread java.lang.Thread.currentThread()in methods that have already been compiled.
2026-03-26 17:01:10.207  5723-5723  assweave.bridg          com.classweave.bridge                W  Redefining intrinsic method boolean java.lang.Thread.interrupted(). This may cause the unexpected use of the original definition of boolean java.lang.Thread.interrupted()in methods that have already been compiled.
2026-03-26 17:01:10.209  5723-5723  Compatibil...geReporter com.classweave.bridge                D  Compat change id reported: 171979766; UID 10088; state: ENABLED
2026-03-26 17:01:10.489  5723-5723  GraphicsEnvironment     com.classweave.bridge                V  ANGLE Developer option for 'com.classweave.bridge' set to: 'default'
2026-03-26 17:01:10.489  5723-5723  GraphicsEnvironment     com.classweave.bridge                V  ANGLE GameManagerService for com.classweave.bridge: false
2026-03-26 17:01:10.489  5723-5723  GraphicsEnvironment     com.classweave.bridge                V  Neither updatable production driver nor prerelease driver is supported.
2026-03-26 17:01:10.492  5723-5723  NetworkSecurityConfig   com.classweave.bridge                D  No Network Security Config specified, using platform default
2026-03-26 17:01:10.492  5723-5723  NetworkSecurityConfig   com.classweave.bridge                D  No Network Security Config specified, using platform default
2026-03-26 17:01:10.864  5723-5723  RenderThread            com.classweave.bridge                I  type=1400 audit(0.0:21087): avc: denied { open } for path="/dev/__properties__/u:object_r:vendor_default_prop:s0" dev="tmpfs" ino=281 scontext=u:r:untrusted_app:s0:c88,c256,c512,c768 tcontext=u:object_r:vendor_default_prop:s0 tclass=file permissive=1 app=com.classweave.bridge
2026-03-26 17:01:10.867  5723-5739  mali_so                 com.classweave.bridge                I  [File] : hardware/arm/maliT760/driver/product/base/src/mali_base_kbase.c; [Line] : 1392; [Func] : base_context_deal_with_version_affairs_rk_ext;
                                                                                                    arm_release_ver of this mali_so is 'g18p0-01eac0', rk_so_ver is '2 '.
2026-03-26 17:01:10.867  5723-5739  mali_so                 com.classweave.bridge                I  [File] : hardware/arm/maliT760/driver/product/base/src/mali_base_kbase.c; [Line] : 1408; [Func] : base_context_deal_with_version_affairs_rk_ext;
                                                                                                    arm_release_vers are match. to set the full mali_ver 'g18p0-01eac0-2' as value of 'sys.gmali.version'.
2026-03-26 17:01:12.208  5723-5734  System                  com.classweave.bridge                W  A resource failed to call close. 
2026-03-26 17:01:12.476  5723-5723  assweave.bridg          com.classweave.bridge                W  Class androidx.compose.runtime.snapshots.SnapshotStateList failed lock verification and will run slower.
                                                                                                    Common causes for lock verification issues are non-optimized dex code
                                                                                                    and incorrect proguard optimizations.
2026-03-26 17:01:15.886  5723-5755  ClassWeaveBridge:USB    com.classweave.bridge                D  Connected to 127.0.0.1:9000
2026-03-26 17:01:15.892  5723-5723  ClassWeaveBridge:NEARBY com.classweave.bridge                D  Cannot advertise:
                                                                                                    GMS: OK (v212418046)
                                                                                                    Bluetooth: ON
                                                                                                    Wi-Fi: OFF (Wi-Fi Direct OK)
                                                                                                    Location: OFF
                                                                                                    Permissions: ALL GRANTED
                                                                                                    Nearby: NOT READY
2026-03-26 17:01:15.892  5723-5723  ClassWeaveBridge:BRIDGE com.classweave.bridge                D  Bridge started
2026-03-26 17:01:15.969  5723-5723  ClassWeave...ge:SESSION com.classweave.bridge                D  USB connected, sending session.hello
2026-03-26 17:01:16.009  5723-5755  ClassWeaveBridge:USB    com.classweave.bridge                D  RX ← SYSTEM.session.welcome [B2C23A6E]
2026-03-26 17:01:16.011  5723-5755  ClassWeaveBridge:USB    com.classweave.bridge                D  RX ← SYSTEM.presence.update [94671ED5]
2026-03-26 17:01:16.023  5723-5731  assweave.bridg          com.classweave.bridge                I  Compiler allocated 4509KB to compile void com.classweave.bridge.ui.MainScreenKt$MainContent$1.invoke(androidx.compose.runtime.Composer, int)
2026-03-26 17:01:16.027  5723-5723  ClassWeaveBridge:USB    com.classweave.bridge                D  TX → SYSTEM.session.hello [759e7b6d]
2026-03-26 17:01:16.067  5723-5723  ClassWeave...ge:SESSION com.classweave.bridge                D  Session active: sess_20260326_001
2026-03-26 17:01:16.068  5723-5723  ClassWeaveBridge:FWD    com.classweave.bridge                D  ↓ Broadcast SYSTEM.presence.update → 0 android clients
2026-03-26 17:01:16.556  5723-5759  ProfileInstaller        com.classweave.bridge                D  Installing profile for com.classweave.bridge
2026-03-26 17:01:31.098  5723-5723  ClassWeaveBridge:USB    com.classweave.bridge                D  TX → SYSTEM.heartbeat.ping [b931d93b]
2026-03-26 17:01:31.104  5723-5755  ClassWeaveBridge:USB    com.classweave.bridge                D  RX ← SYSTEM.heartbeat.pong [A63ACA04]
2026-03-26 17:01:31.105  5723-5723  ClassWeave...ge:SESSION com.classweave.bridge                D  Heartbeat pong received
2026-03-26 17:01:46.106  5723-5723  ClassWeaveBridge:USB    com.classweave.bridge                D  TX → SYSTEM.bridge.status [73b339b3]
2026-03-26 17:01:46.108  5723-5723  ClassWeaveBridge:USB    com.classweave.bridge                D  TX → SYSTEM.heartbeat.ping [a677153f]
2026-03-26 17:01:46.172  5723-5755  ClassWeaveBridge:USB    com.classweave.bridge                D  RX ← SYSTEM.heartbeat.pong [2379365B]
2026-03-26 17:01:46.204  5723-5723  ClassWeave...ge:SESSION com.classweave.bridge                D  Heartbeat pong received
2026-03-26 17:02:01.117  5723-5723  ClassWeaveBridge:USB    com.classweave.bridge                D  TX → SYSTEM.heartbeat.ping [c1cd95a7]
2026-03-26 17:02:01.122  5723-5755  ClassWeaveBridge:USB    com.classweave.bridge                D  RX ← SYSTEM.heartbeat.pong [8C40D4CF]
2026-03-26 17:02:01.124  5723-5723  ClassWeave...ge:SESSION com.classweave.bridge                D  Heartbeat pong received
2026-03-26 17:02:16.131  5723-5723  ClassWeaveBridge:USB    com.classweave.bridge                D  TX → SYSTEM.bridge.status [3da94e39]
2026-03-26 17:02:16.144  5723-5723  ClassWeaveBridge:USB    com.classweave.bridge                D  TX → SYSTEM.heartbeat.ping [f88611e3]
2026-03-26 17:02:16.210  5723-5755  ClassWeaveBridge:USB    com.classweave.bridge                D  RX ← SYSTEM.heartbeat.pong [3C0E79F9]
2026-03-26 17:02:16.230  5723-5723  ClassWeave...ge:SESSION com.classweave.bridge                D  Heartbeat pong received
2026-03-26 17:02:31.165  5723-5723  ClassWeaveBridge:USB    com.classweave.bridge                D  TX → SYSTEM.heartbeat.ping [a4b404db]
2026-03-26 17:02:31.171  5723-5755  ClassWeaveBridge:USB    com.classweave.bridge                D  RX ← SYSTEM.heartbeat.pong [F2BDA71E]
2026-03-26 17:02:31.173  5723-5723  ClassWeave...ge:SESSION com.classweave.bridge                D  Heartbeat pong received
2026-03-26 17:02:46.154  5723-5723  ClassWeaveBridge:USB    com.classweave.bridge                D  TX → SYSTEM.bridge.status [02a68748]
2026-03-26 17:02:46.198  5723-5723  ClassWeaveBridge:USB    com.classweave.bridge                D  TX → SYSTEM.heartbeat.ping [69b0fc1c]
2026-03-26 17:02:46.210  5723-5755  ClassWeaveBridge:USB    com.classweave.bridge                D  RX ← SYSTEM.heartbeat.pong [7EEF1D39]
2026-03-26 17:02:46.230  5723-5723  ClassWeave...ge:SESSION com.classweave.bridge                D  Heartbeat pong received
2026-03-26 17:03:01.219  5723-5723  ClassWeaveBridge:USB    com.classweave.bridge                D  TX → SYSTEM.heartbeat.ping [74930d78]
2026-03-26 17:03:01.227  5723-5755  ClassWeaveBridge:USB    com.classweave.bridge                D  RX ← SYSTEM.heartbeat.pong [AA5B4E4E]
2026-03-26 17:03:01.229  5723-5723  ClassWeave...ge:SESSION com.classweave.bridge                D  Heartbeat pong received
2026-03-26 17:03:16.177  5723-5723  ClassWeaveBridge:USB    com.classweave.bridge                D  TX → SYSTEM.bridge.status [17ca6a8b]
2026-03-26 17:03:16.247  5723-5723  ClassWeaveBridge:USB    com.classweave.bridge                D  TX → SYSTEM.heartbeat.ping [dee91fbe]
2026-03-26 17:03:16.250  5723-5755  ClassWeaveBridge:USB    com.classweave.bridge                D  RX ← SYSTEM.heartbeat.pong [28DD4F05]
2026-03-26 17:03:16.259  5723-5723  ClassWeave...ge:SESSION com.classweave.bridge                D  Heartbeat pong received
2026-03-26 17:03:31.268  5723-5723  ClassWeaveBridge:USB    com.classweave.bridge                D  TX → SYSTEM.heartbeat.ping [bac662aa]
2026-03-26 17:03:31.280  5723-5755  ClassWeaveBridge:USB    com.classweave.bridge                D  RX ← SYSTEM.heartbeat.pong [0420A644]
2026-03-26 17:03:31.281  5723-5723  ClassWeave...ge:SESSION com.classweave.bridge                D  Heartbeat pong received
2026-03-26 17:03:46.200  5723-5723  ClassWeaveBridge:USB    com.classweave.bridge                D  TX → SYSTEM.bridge.status [c4420b8a]
2026-03-26 17:03:46.279  5723-5723  ClassWeaveBridge:USB    com.classweave.bridge                D  TX → SYSTEM.heartbeat.ping [4e9f76ad]
2026-03-26 17:03:46.287  5723-5755  ClassWeaveBridge:USB    com.classweave.bridge                D  RX ← SYSTEM.heartbeat.pong [49E62B23]
2026-03-26 17:03:46.295  5723-5723  ClassWeave...ge:SESSION com.classweave.bridge                D  Heartbeat pong received
2026-03-26 17:04:01.295  5723-5723  ClassWeaveBridge:USB    com.classweave.bridge                D  TX → SYSTEM.heartbeat.ping [42512fe1]
2026-03-26 17:04:01.299  5723-5755  ClassWeaveBridge:USB    com.classweave.bridge                D  RX ← SYSTEM.heartbeat.pong [BE290A2F]
2026-03-26 17:04:01.310  5723-5723  ClassWeave...ge:SESSION com.classweave.bridge                D  Heartbeat pong received
2026-03-26 17:04:16.224  5723-5723  ClassWeaveBridge:USB    com.classweave.bridge                D  TX → SYSTEM.bridge.status [b0e4745b]
2026-03-26 17:04:16.298  5723-5723  ClassWeaveBridge:USB    com.classweave.bridge                D  TX → SYSTEM.heartbeat.ping [bafad0fd]
2026-03-26 17:04:16.310  5723-5755  ClassWeaveBridge:USB    com.classweave.bridge                D  RX ← SYSTEM.heartbeat.pong [8EB63C4B]
2026-03-26 17:04:16.324  5723-5723  ClassWeave...ge:SESSION com.classweave.bridge                D  Heartbeat pong received
```

## Prompt 16

```text
打开了
Failed to open APK '/data/app/~~stbaoQ-VetvlM5sQgp5FqQ==/com.classweave.bridge-JPhzkYo8WLFOykhKAQ8qbw==/base.apk': I/O error
2026-03-26 17:06:56.315   953-953   ndroid.setting          com.android.settings                 E  Failed to open APK '/data/app/~~stbaoQ-VetvlM5sQgp5FqQ==/com.classweave.bridge-JPhzkYo8WLFOykhKAQ8qbw==/base.apk': I/O error
2026-03-26 17:06:56.315   953-953   ResourcesManager        com.android.settings                 E  failed to add asset path '/data/app/~~stbaoQ-VetvlM5sQgp5FqQ==/com.classweave.bridge-JPhzkYo8WLFOykhKAQ8qbw==/base.apk'
                                                                                                    java.io.IOException: Failed to load asset path /data/app/~~stbaoQ-VetvlM5sQgp5FqQ==/com.classweave.bridge-JPhzkYo8WLFOykhKAQ8qbw==/base.apk
                                                                                                    	at android.content.res.ApkAssets.nativeLoad(Native Method)
                                                                                                    	at android.content.res.ApkAssets.<init>(ApkAssets.java:295)
                                                                                                    	at android.content.res.ApkAssets.loadFromPath(ApkAssets.java:144)
                                                                                                    	at android.app.ResourcesManager.loadApkAssets(ResourcesManager.java:468)
                                                                                                    	at android.app.ResourcesManager.access$000(ResourcesManager.java:85)
                                                                                                    	at android.app.ResourcesManager$ApkAssetsSupplier.load(ResourcesManager.java:182)
                                                                                                    	at android.app.ResourcesManager.createAssetManager(ResourcesManager.java:544)
                                                                                                    	at android.app.ResourcesManager.createResourcesImpl(ResourcesManager.java:626)
                                                                                                    	at android.app.ResourcesManager.findOrCreateResourcesImplForKeyLocked(ResourcesManager.java:719)
                                                                                                    	at android.app.ResourcesManager.createResources(ResourcesManager.java:1066)
                                                                                                    	at android.app.ResourcesManager.getResources(ResourcesManager.java:1169)
                                                                                                    	at android.app.ActivityThread.getTopLevelResources(ActivityThread.java:2415)
                                                                                                    	at android.app.ApplicationPackageManager.getResourcesForApplication(ApplicationPackageManager.java:1781)
                                                                                                    	at android.app.ApplicationPackageManager.getResourcesForApplication(ApplicationPackageManager.java:1767)
                                                                                                    	at android.app.ApplicationPackageManager.getDrawable(ApplicationPackageManager.java:1536)
                                                                                                    	at android.app.ApplicationPackageManager.loadUnbadgedItemIcon(ApplicationPackageManager.java:3059)
                                                                                                    	at android.content.pm.PackageItemInfo.loadUnbadgedIcon(PackageItemInfo.java:290)
                                                                                                    	at com.android.settingslib.Utils.getBadgedIcon(Utils.java:536)
                                                                                                    	at com.android.settings.applications.AppsPreferenceController.displayRecentApps(AppsPreferenceController.java:207)
                                                                                                    	at com.android.settings.applications.AppsPreferenceController.refreshUi(AppsPreferenceController.java:127)
                                                                                                    	at com.android.settings.applications.AppsPreferenceController.displayPreference(AppsPreferenceController.java:102)
                                                                                                    	at com.android.settings.dashboard.DashboardFragment.lambda$displayResourceTilesToScreen$7(DashboardFragment.java:342)
                                                                                                    	at com.android.settings.dashboard.DashboardFragment.$r8$lambda$7KgqziyHu5rnhM8JHZ4buqOlhzM(Unknown Source:0)
                                                                                                    	at com.android.settings.dashboard.DashboardFragment$$ExternalSyntheticLambda2.accept(Unknown Source:4)
                                                                                                    	at java.util.stream.ForEachOps$ForEachOp$OfRef.accept(ForEachOps.java:184)
                                                                                                    	at java.util.ArrayList$ArrayListSpliterator.forEachRemaining(ArrayList.java:1390)
                                                                                                    	at java.util.stream.ReferencePipeline$Head.forEach(ReferencePipeline.java:604)
                                                                                                    	at java.util.stream.ReferencePipeline$7$1.accept(ReferencePipeline.java:283)
                                                                                                    	at java.util.Iterator.forEachRemaining(Iterator.java:116)
                                                                                                    	at java.util.Spliterators$IteratorSpliterator.forEachRemaining(Spliterators.java:1801)
                                                                                                    	at java.util.stream.AbstractPipeline.copyInto(AbstractPipeline.java:485)
                                                                                                    	at java.util.stream.AbstractPipeline.wrapAndCopyInto(AbstractPipeline.java:475)
                                                                                                    	at java.util.stream.ForEachOps$ForEachOp.evaluateSequential(ForEachOps.java:151)
                                                                                                    	at java.util.stream.ForEachOps$ForEachOp.evaluateSequential(ForEachOps.java:133)
                                                                                                    	at java.util.stream.AbstractPipeline.evaluate(AbstractPipeline.java:236)
                                                                                                    	at java.util.stream.ReferencePipeline.forEach(ReferencePipeline.java:435)
                                                                                                    	at com.android.settings.dashboard.DashboardFragment.displayResourceTilesToScreen(DashboardFragment.java:341)
                                                                                                    	at com.android.settings.dashboard.DashboardFragment.displayResourceTiles(DashboardFragment.java:333)
                                                                                                    	at com.android.settings.dashboard.DashboardFragment.refreshAllPreferences(DashboardFragment.java:448)
                                                                                                    	at com.android.settings.dashboard.DashboardFragment.onCreatePreferences(DashboardFragment.java:185)
                                                                                                    	at androidx.preference.PreferenceFragmentCompat.onCreate(PreferenceFragmentCompat.java:161)
                                                                                                    	at com.android.settingslib.core.lifecycle.ObservablePreferenceFragment.onCreate(ObservablePreferenceFragment.java:61)

但是还是NOT Ready
```

## Prompt 17

```text
Missing required permissions, aborting call to startAdvertising() for endpointInfo [ 0x43 0x6c 0x61 0x73 0x73 0x57 0x65 0x61 0x76 0x65 0x2d 0x42 0x72 0x69 0x64 0x67 0x65 ] and serviceId com.classweave.bridge [CONTEXT service_id=54 ]
```

## Prompt 18

```text
还是不行，完整日志
 FATAL EXCEPTION: main
                                                                                                    Process: com.android.gallery3d, PID: 6549
                                                                                                    java.lang.RuntimeException: Unable to start receiver com.android.gallery3d.app.PackagesMonitor: android.app.BackgroundServiceStartNotAllowedException: Not allowed to start service Intent { act=android.intent.action.PACKAGE_CHANGED dat=package:com.classweave.bridge flg=0x5000010 cmp=com.android.gallery3d/.app.PackagesMonitor$AsyncService (has extras) }: app is in background uid UidRecord{bb72ca7 u0a70 RCVR idle change:idle|uncached procs:0 seq(0,0,0)}
                                                                                                    	at android.app.ActivityThread.handleReceiver(ActivityThread.java:4384)
                                                                                                    	at android.app.ActivityThread.access$1600(ActivityThread.java:256)
                                                                                                    	at android.app.ActivityThread$H.handleMessage(ActivityThread.java:2102)
                                                                                                    	at android.os.Handler.dispatchMessage(Handler.java:106)
                                                                                                    	at android.os.Looper.loopOnce(Looper.java:201)
                                                                                                    	at android.os.Looper.loop(Looper.java:288)
                                                                                                    	at android.app.ActivityThread.main(ActivityThread.java:7870)
                                                                                                    	at java.lang.reflect.Method.invoke(Native Method)
                                                                                                    	at com.android.internal.os.RuntimeInit$MethodAndArgsCaller.run(RuntimeInit.java:548)
                                                                                                    	at com.android.internal.os.ZygoteInit.main(ZygoteInit.java:1003)
                                                                                                    Caused by: android.app.BackgroundServiceStartNotAllowedException: Not allowed to start service Intent { act=android.intent.action.PACKAGE_CHANGED dat=package:com.classweave.bridge flg=0x5000010 cmp=com.android.gallery3d/.app.PackagesMonitor$AsyncService (has extras) }: app is in background uid UidRecord{bb72ca7 u0a70 RCVR idle change:idle|uncached procs:0 seq(0,0,0)}
                                                                                                    	at android.app.ContextImpl.startServiceCommon(ContextImpl.java:1870)
                                                                                                    	at android.app.ContextImpl.startService(ContextImpl.java:1826)
                                                                                                    	at android.content.ContextWrapper.startService(ContextWrapper.java:776)
                                                                                                    	at android.content.ContextWrapper.startService(ContextWrapper.java:776)
                                                                                                    	at com.android.gallery3d.app.PackagesMonitor.onReceive(PackagesMonitor.java:40)
                                                                                                    	at android.app.ActivityThread.handleReceiver(ActivityThread.java:4375)
                                                                                                    	at android.app.ActivityThread.access$1600(ActivityThread.java:256) 
                                                                                                    	at android.app.ActivityThread$H.handleMessage(ActivityThread.java:2102) 
                                                                                                    	at android.os.Handler.dispatchMessage(Handler.java:106) 
                                                                                                    	at android.os.Looper.loopOnce(Looper.java:201) 
                                                                                                    	at android.os.Looper.loop(Looper.java:288) 
                                                                                                    	at android.app.ActivityThread.main(ActivityThread.java:7870) 
                                                                                                    	at java.lang.reflect.Method.invoke(Native Method) 
                                                                                                    	at com.android.internal.os.RuntimeInit$MethodAndArgsCaller.run(RuntimeInit.java:548) 
                                                                                                    	at com.android.internal.os.ZygoteInit.main(ZygoteInit.java:1003) 

  E  Missing required permissions, aborting call to startAdvertising() for endpointInfo [ 0x43 0x6c 0x61 0x73 0x73 0x57 0x65 0x61 0x76 0x65 0x2d 0x42 0x72 0x69 0x64 0x67 0x65 ] and serviceId com.classweave.bridge [CONTEXT service_id=54 ]
Nearby Advertising FAILED 8030 MISSING PERSSION BLUETOOTH  8030 ApiException
```

## Prompt 19

```text
13 错误代码
```

## Prompt 20

```text
=== PERMISSION DUMP (API 32) ===
                                                                                                      android.permission.BLUETOOTH → GRANTED
                                                                                                      android.permission.BLUETOOTH_ADMIN → GRANTED
                                                                                                      android.permission.BLUETOOTH_ADVERTISE → GRANTED
                                                                                                      android.permission.BLUETOOTH_CONNECT → GRANTED
                                                                                                      android.permission.BLUETOOTH_SCAN → GRANTED
                                                                                                      android.permission.ACCESS_FINE_LOCATION → GRANTED
                                                                                                      android.permission.ACCESS_COARSE_LOCATION → GRANTED
                                                                                                      android.permission.NEARBY_WIFI_DEVICES → DENIED
                                                                                                      android.permission.ACCESS_WIFI_STATE → GRANTED
                                                                                                      android.permission.CHANGE_WIFI_STATE → GRANTED
                                                                                                      android.permission.CHANGE_NETWORK_STATE → GRANTED
                                                                                                      android.permission.ACCESS_NETWORK_STATE → GRANTED
                                                                                                      BluetoothAdapter: true, enabled=true
                                                                                                      Location enabled: true
```

## Prompt 21

```text
还是13 ERROR StatusCode=13, class=ApiException
```

## Prompt 22

```text
=== HARDWARE INFO ===
                                                                                                      FEATURE_BLUETOOTH: true
                                                                                                      FEATURE_BLUETOOTH_LE: true
                                                                                                      FEATURE_WIFI: true
                                                                                                      FEATURE_WIFI_DIRECT: true
                                                                                                      Wi-Fi enabled: true
                                                                                                      Device: rockchip orangepi5b (rk30sdk)
                                                                                                      Android: 12 (API 32)
                                                                                                      GMS version: 21.24.18 (150400-383468479)
2026-03-26 17:26:42.251  7229-7229  ClassWeaveBridge:NEARBY com.classweave.bridge                D  === PERMISSION DUMP (API 32) ===
                                                                                                      android.permission.BLUETOOTH → GRANTED
                                                                                                      android.permission.BLUETOOTH_ADMIN → GRANTED
                                                                                                      android.permission.BLUETOOTH_ADVERTISE → GRANTED
                                                                                                      android.permission.BLUETOOTH_CONNECT → GRANTED
                                                                                                      android.permission.BLUETOOTH_SCAN → GRANTED
                                                                                                      android.permission.ACCESS_FINE_LOCATION → GRANTED
                                                                                                      android.permission.ACCESS_COARSE_LOCATION → GRANTED
                                                                                                      android.permission.NEARBY_WIFI_DEVICES → DENIED
                                                                                                      android.permission.ACCESS_WIFI_STATE → GRANTED
                                                                                                      android.permission.CHANGE_WIFI_STATE → GRANTED
                                                                                                      android.permission.CHANGE_NETWORK_STATE → GRANTED
                                                                                                      android.permission.ACCESS_NETWORK_STATE → GRANTED
                                                                                                      BluetoothAdapter: true, enabled=true
                                                                                                      Location enabled: true
2026-03-26 17:26:42.251  7229-7229  ClassWeaveBridge:NEARBY com.classweave.bridge                D  Trying strategy: P2P_STAR
2026-03-26 17:26:42.256  7229-7229  ClassWeaveBridge:BRIDGE com.classweave.bridge                D  Bridge started
2026-03-26 17:26:42.327  7229-7229  ClassWeave...ge:SESSION com.classweave.bridge                D  USB connected, sending session.hello
2026-03-26 17:26:42.356  7229-7267  ClassWeaveBridge:USB    com.classweave.bridge                D  RX ← SYSTEM.session.welcome [116977B0]
2026-03-26 17:26:42.357  7229-7267  ClassWeaveBridge:USB    com.classweave.bridge                D  RX ← SYSTEM.presence.update [940F7D9A]
2026-03-26 17:26:42.368  7229-7229  ClassWeaveBridge:USB    com.classweave.bridge                D  TX → SYSTEM.session.hello [22509273]
2026-03-26 17:26:42.370  7229-7229  ClassWeave...ge:SESSION com.classweave.bridge                D  Session active: sess_20260326_001
2026-03-26 17:26:42.371  7229-7229  ClassWeaveBridge:FWD    com.classweave.bridge                D  ↓ Broadcast SYSTEM.presence.update → 0 android clients
2026-03-26 17:26:42.388  7229-7229  ClassWeaveBridge:NEARBY com.classweave.bridge                D  Advertising FAILED with P2P_STAR: msg=13: ERROR, statusCode=13, statusMsg=ERROR, hasResolution=false, class=ApiException
2026-03-26 17:26:42.388  7229-7229  ClassWeaveBridge:NEARBY com.classweave.bridge                D  Retrying with P2P_CLUSTER strategy...
2026-03-26 17:26:42.388  7229-7229  ClassWeaveBridge:NEARBY com.classweave.bridge                D  Trying strategy: P2P_CLUSTER
2026-03-26 17:26:42.410  7229-7229  ClassWeaveBridge:NEARBY com.classweave.bridge                D  Advertising FAILED with P2P_CLUSTER: msg=13: ERROR, statusCode=13, statusMsg=ERROR, hasResolution=false, class=ApiException
2026-03-26 17:26:42.410  7229-7229  ClassWeaveBridge:NEARBY com.classweave.bridge                D  Retrying with P2P_POINT_TO_POINT strategy...
2026-03-26 17:26:42.410  7229-7229  ClassWeaveBridge:NEARBY com.classweave.bridge                D  Trying strategy: P2P_POINT_TO_POINT
2026-03-26 17:26:42.421  7229-7229  ClassWeaveBridge:NEARBY com.classweave.bridge                D  Advertising FAILED with P2P_POINT_TO_POINT: msg=13: ERROR, statusCode=13, statusMsg=ERROR, hasResolution=false, class=ApiException
2026-03-26 17:26:42.421  7229-7229  ClassWeaveBridge:NEARBY com.classweave.bridge                D  All strategies failed. Nearby Connections may not be supported on this device.
2026-03-26 17:26:57.407  7229-7229  ClassWeaveBridge:USB    com.classweave.bridge                D  TX → SYSTEM.heartbeat.ping [a01e18ef]
2026-03-26 17:26:57.412  7229-7267  ClassWeaveBridge:USB    com.classweave.bridge                D  RX ← SYSTEM.heartbeat.pong [DBB53CA4]
2026-03-26 17:26:57.413  7229-7229  ClassWeave...ge:SESSION com.classweave.bridge                D  Heartbeat pong received

系统日志 Failed with  P2P_CLUSTER msg=13  hasResolution=false
```

## Prompt 23

```text
有其他解决方案吗，我不想使用系统wifi对接的方式，想在APP里面直接完成
```

## Prompt 24

```text
方案一
```

## Prompt 25

```text
2026-03-26 17:59:45.883 27431-27431 CW-BT                   report.mem.mi.classweave_client      I  Discovery finished
2026-03-26 17:59:45.883 27431-27431 CW-BT                   report.mem.mi.classweave_client      I  No bridge found, restarting discovery
```

## Prompt 26

```text
---------------------------- PROCESS STARTED (30236) for package report.mem.mi.classweave_client ----------------------------
2026-03-26 18:11:41.287 30236-30236 ziparchive              report.mem.mi.classweave_client      W  Unable to open '/data/app/~~6sJ6GaWW97g4_1IYbT_ORw==/report.mem.mi.classweave_client-J3zgRDzrmnYcLZOCfN5aDg==/base.dm': No such file or directory
2026-03-26 18:11:41.287 30236-30236 ziparchive              report.mem.mi.classweave_client      W  Unable to open '/data/app/~~6sJ6GaWW97g4_1IYbT_ORw==/report.mem.mi.classweave_client-J3zgRDzrmnYcLZOCfN5aDg==/base.dm': No such file or directory
2026-03-26 18:11:41.380 30236-30236 Perf                    report.mem.mi.classweave_client      I  Connecting to perf service.
2026-03-26 18:11:41.385 30236-30236 GraphicsEnvironment     report.mem.mi.classweave_client      V  ANGLE Developer option for 'report.mem.mi.classweave_client' set to: 'default'
2026-03-26 18:11:41.385 30236-30236 GraphicsEnvironment     report.mem.mi.classweave_client      V  ANGLE GameManagerService for report.mem.mi.classweave_client: false
2026-03-26 18:11:41.385 30236-30236 GraphicsEnvironment     report.mem.mi.classweave_client      V  App is not on the allowlist for updatable production driver.
2026-03-26 18:11:41.388 30236-30236 ForceDarkHelperStubImpl report.mem.mi.classweave_client      I  initialize for report.mem.mi.classweave_client , ForceDarkOrigin
2026-03-26 18:11:41.389 30236-30236 assweave_client         report.mem.mi.classweave_client      D  JNI_OnLoad success
2026-03-26 18:11:41.389 30236-30236 MiuiForceDarkConfig     report.mem.mi.classweave_client      I  setConfig density:2.750000, mainRule:0, secondaryRule:0, tertiaryRule:0
2026-03-26 18:11:41.391 30236-30236 NetworkSecurityConfig   report.mem.mi.classweave_client      D  No Network Security Config specified, using platform default
2026-03-26 18:11:41.391 30236-30236 NetworkSecurityConfig   report.mem.mi.classweave_client      D  No Network Security Config specified, using platform default
2026-03-26 18:11:41.417 30236-30236 libc                    report.mem.mi.classweave_client      W  Access denied finding property "ro.vendor.df.effect.conflict"
2026-03-26 18:11:41.426 30236-30268 FlutterJNI              report.mem.mi.classweave_client      D  Beginning load of flutter...
2026-03-26 18:11:41.427 30236-30269 ResourceExtractor       report.mem.mi.classweave_client      I  Found extracted resources res_timestamp-1-1774519123349
2026-03-26 18:11:41.432 30236-30268 FlutterJNI              report.mem.mi.classweave_client      D  flutter (null) was loaded normally!
2026-03-26 18:11:41.443 30236-30267 ViewContentFactory      report.mem.mi.classweave_client      D  initViewContentFetcherClass
2026-03-26 18:11:41.443 30236-30267 ViewContentFactory      report.mem.mi.classweave_client      D  getInterceptorPackageInfo
2026-03-26 18:11:41.444 30236-30267 ViewContentFactory      report.mem.mi.classweave_client      D  getInitialApplication took 0ms
2026-03-26 18:11:41.444 30236-30267 ViewContentFactory      report.mem.mi.classweave_client      D  packageInfo.packageName: com.miui.catcherpatch
2026-03-26 18:11:41.449 30236-30236 assweave_client         report.mem.mi.classweave_client      W  Accessing hidden method Landroid/window/BackEvent;->getTouchX()F (blocked, linking, denied)
2026-03-26 18:11:41.449 30236-30236 assweave_client         report.mem.mi.classweave_client      W  Accessing hidden method Landroid/window/BackEvent;->getTouchY()F (blocked, linking, denied)
2026-03-26 18:11:41.449 30236-30236 assweave_client         report.mem.mi.classweave_client      W  Accessing hidden method Landroid/window/BackEvent;->getProgress()F (blocked, linking, denied)
2026-03-26 18:11:41.449 30236-30236 assweave_client         report.mem.mi.classweave_client      W  Accessing hidden method Landroid/window/BackEvent;->getSwipeEdge()I (blocked, linking, denied)
2026-03-26 18:11:41.449 30236-30236 assweave_client         report.mem.mi.classweave_client      W  Accessing hidden method Landroid/window/BackEvent;->getProgress()F (blocked, linking, denied)
2026-03-26 18:11:41.449 30236-30236 assweave_client         report.mem.mi.classweave_client      W  Accessing hidden method Landroid/window/BackEvent;->getSwipeEdge()I (blocked, linking, denied)
2026-03-26 18:11:41.450 30236-30267 ViewContentFactory      report.mem.mi.classweave_client      D  initViewContentFetcherClass took 6ms
2026-03-26 18:11:41.450 30236-30267 ContentCatcher          report.mem.mi.classweave_client      I  ViewContentFetcher : ViewContentFetcher
2026-03-26 18:11:41.450 30236-30267 ViewContentFactory      report.mem.mi.classweave_client      D  createInterceptor took 7ms
2026-03-26 18:11:41.451 30236-30267 ContentCatcherManager   report.mem.mi.classweave_client      E  failed to get ContentCatcherService.
2026-03-26 18:11:41.451 30236-30267 ContentCatcherManager   report.mem.mi.classweave_client      E  failed to get ContentCatcherService.
2026-03-26 18:11:41.467 30236-30271 vulkan                  report.mem.mi.classweave_client      D  searching for layers in '/data/app/~~6sJ6GaWW97g4_1IYbT_ORw==/report.mem.mi.classweave_client-J3zgRDzrmnYcLZOCfN5aDg==/lib/arm64'
2026-03-26 18:11:41.468 30236-30271 vulkan                  report.mem.mi.classweave_client      D  searching for layers in '/data/app/~~6sJ6GaWW97g4_1IYbT_ORw==/report.mem.mi.classweave_client-J3zgRDzrmnYcLZOCfN5aDg==/base.apk!/lib/arm64-v8a'
2026-03-26 18:11:41.472 30236-30271 vulkan                  report.mem.mi.classweave_client      D  added global layer 'VK_LAYER_KHRONOS_validation' from library '/data/app/~~6sJ6GaWW97g4_1IYbT_ORw==/report.mem.mi.classweave_client-J3zgRDzrmnYcLZOCfN5aDg==/base.apk!/lib/arm64-v8a/libVkLayer_khronos_validation.so'
2026-03-26 18:11:41.481 30236-30271 AdrenoVK-0              report.mem.mi.classweave_client      I  ===== BEGIN DUMP OF OVERRIDDEN SETTINGS =====
2026-03-26 18:11:41.481 30236-30271 AdrenoVK-0              report.mem.mi.classweave_client      I  ===== END DUMP OF OVERRIDDEN SETTINGS =====
2026-03-26 18:11:41.482 30236-30271 AdrenoVK-0              report.mem.mi.classweave_client      I  QUALCOMM build          : db3d445dbc, Ia06b22fa1a
                                                                                                    Build Date              : 10/04/21
                                                                                                    Shader Compiler Version : EV031.32.02.16
                                                                                                    Local Branch            : 
                                                                                                    Remote Branch           : 
                                                                                                    Remote Branch           : 
                                                                                                    Reconstruct Branch      : 
2026-03-26 18:11:41.482 30236-30271 AdrenoVK-0              report.mem.mi.classweave_client      I  Build Config            : S P 10.0.7 AArch64
2026-03-26 18:11:41.482 30236-30271 AdrenoVK-0              report.mem.mi.classweave_client      I  Driver Path             : /vendor/lib64/hw/vulkan.adreno.so
2026-03-26 18:11:41.486 30236-30271 flutter                 report.mem.mi.classweave_client      I  [IMPORTANT:flutter/shell/platform/android/android_context_vk_impeller.cc(62)] Using the Impeller rendering backend (Vulkan).
2026-03-26 18:11:41.488 30236-30271 AdrenoGLES-0            report.mem.mi.classweave_client      I  QUALCOMM build                   : db3d445dbc, Ia06b22fa1a
                                                                                                    Build Date                       : 10/04/21
                                                                                                    OpenGL ES Shader Compiler Version: EV031.32.02.16
                                                                                                    Local Branch                     : 
                                                                                                    Remote Branch                    : 
                                                                                                    Remote Branch                    : 
                                                                                                    Reconstruct Branch               : 
2026-03-26 18:11:41.488 30236-30271 AdrenoGLES-0            report.mem.mi.classweave_client      I  Build Config                     : S P 10.0.7 AArch64
2026-03-26 18:11:41.488 30236-30271 AdrenoGLES-0            report.mem.mi.classweave_client      I  Driver Path                      : /vendor/lib64/egl/libGLESv2_adreno.so
2026-03-26 18:11:41.490 30236-30271 AdrenoGLES-0            report.mem.mi.classweave_client      I  PFP: 0x016dd093, ME: 0x00000000
2026-03-26 18:11:41.498 30236-30271 libc                    report.mem.mi.classweave_client      W  Access denied finding property "vendor.migl.debug"
2026-03-26 18:11:41.501 30236-30271 flutter                 report.mem.mi.classweave_client      I  [IMPORTANT:flutter/shell/platform/android/android_context_gl_impeller.cc(104)] Using the Impeller rendering backend (OpenGLES).
2026-03-26 18:11:41.560 30236-30284 flutter                 report.mem.mi.classweave_client      I  The Dart VM service is listening on http://127.0.0.1:40849/vWjbkqubz4o=/
2026-03-26 18:11:41.659 30236-30236 CW-BT                   report.mem.mi.classweave_client      I  BluetoothRfcommPlugin registered
2026-03-26 18:11:41.680 30236-30236 assweave_client         report.mem.mi.classweave_client      W  Accessing hidden method Landroid/view/accessibility/AccessibilityNodeInfo;->getSourceNodeId()J (unsupported,test-api, reflection, allowed)
2026-03-26 18:11:41.680 30236-30236 assweave_client         report.mem.mi.classweave_client      W  Accessing hidden method Landroid/view/accessibility/AccessibilityRecord;->getSourceNodeId()J (unsupported, reflection, allowed)
2026-03-26 18:11:41.680 30236-30236 assweave_client         report.mem.mi.classweave_client      W  Accessing hidden field Landroid/view/accessibility/AccessibilityNodeInfo;->mChildNodeIds:Landroid/util/LongArray; (unsupported, reflection, allowed)
2026-03-26 18:11:41.680 30236-30236 assweave_client         report.mem.mi.classweave_client      W  Accessing hidden method Landroid/util/LongArray;->get(I)J (unsupported, reflection, allowed)
2026-03-26 18:11:41.688 30236-30236 FlutterRenderer         report.mem.mi.classweave_client      D  Width is zero. 0,0
2026-03-26 18:11:41.689 30236-30236 IS_CTS_MODE             report.mem.mi.classweave_client      D  false
2026-03-26 18:11:41.690 30236-30236 MULTI_WINDOW_ENABLED    report.mem.mi.classweave_client      D  false
2026-03-26 18:11:41.691 30236-30236 DecorView[]             report.mem.mi.classweave_client      D  getWindowModeFromSystem  windowmode is 1
2026-03-26 18:11:41.709 30236-30236 DecorView[]             report.mem.mi.classweave_client      D  getWindowModeFromSystem  windowmode is 1
2026-03-26 18:11:41.709 30236-30236 DecorView[]             report.mem.mi.classweave_client      D  updateDecorCaptionStatus windowMode is 1
2026-03-26 18:11:42.143 30236-30236 flutter                 report.mem.mi.classweave_client      I  [Nearby-Dart] EventChannel listener attached
2026-03-26 18:11:42.301 30236-30236 Looper                  report.mem.mi.classweave_client      W  PerfMonitor looperActivity : package=report.mem.mi.classweave_client/.MainActivity time=0ms latency=1035ms running=0ms  procState=-1  historyMsgCount=4
2026-03-26 18:11:42.442 30236-30236 flutter                 report.mem.mi.classweave_client      I  [Nearby-Dart] startDiscovery
2026-03-26 18:11:42.448 30236-30236 flutter                 report.mem.mi.classweave_client      I  [Session] Transport state: TransportState.discovering (phase: SessionPhase.disconnected, wantConnect: false)
2026-03-26 18:11:42.449 30236-30236 FramePredict            report.mem.mi.classweave_client      D  FramePredict init: false
2026-03-26 18:11:42.449 30236-30236 Choreographer           report.mem.mi.classweave_client      I  Skipped 94 frames!  The application may be doing too much work on its main thread.
2026-03-26 18:11:42.485 30236-30236 FlutterRenderer         report.mem.mi.classweave_client      D  Width is zero. 0,0
2026-03-26 18:11:42.496 30236-30236 FlutterJNI              report.mem.mi.classweave_client      D  Sending viewport metrics to the engine.
2026-03-26 18:11:42.498 30236-30264 libEGL                  report.mem.mi.classweave_client      E  pre_cache appList: ,,,
2026-03-26 18:11:42.511 30236-30236 VRI[MainActivity]       report.mem.mi.classweave_client      D  vri.reportNextDraw android.view.ViewRootImpl.performTraversals:4013 android.view.ViewRootImpl.doTraversal:2725 android.view.ViewRootImpl$TraversalRunnable.run:9812 android.view.Choreographer$CallbackRecord.run:1505 android.view.Choreographer$CallbackRecord.run:1513 
2026-03-26 18:11:42.511 30236-30236 SurfaceView             report.mem.mi.classweave_client      D  UPDATE null, mIsCastMode = false
2026-03-26 18:11:42.514 30236-30271 libEGL                  report.mem.mi.classweave_client      E  pre_cache appList: ,,,
2026-03-26 18:11:42.569 30236-30236 Looper                  report.mem.mi.classweave_client      W  PerfMonitor doFrame : time=120ms vsyncFrame=0 latency=1046ms procState=-1 historyMsgCount=4
2026-03-26 18:11:42.641 30236-30271 libboost                report.mem.mi.classweave_client      E  fail to open node: No such file or directory
2026-03-26 18:11:42.649 30236-30259 assweave_client         report.mem.mi.classweave_client      I  ProcessProfilingInfo new_methods=0 is saved saved_to_disk=0 resolve_classes_delay=8000
2026-03-26 18:11:42.662 30236-30236 CW-BT                   report.mem.mi.classweave_client      I  EventChannel onListen — sink ready
2026-03-26 18:11:42.666 30236-30236 CW-BT                   report.mem.mi.classweave_client      D  MethodChannel call: startDiscovery
2026-03-26 18:11:42.666 30236-30236 CW-BT                   report.mem.mi.classweave_client      I  startDiscovery()
2026-03-26 18:11:42.678 30236-30236 CW-BT                   report.mem.mi.classweave_client      I  BT Discovery started
2026-03-26 18:11:42.692 30236-30236 DecorView[]             report.mem.mi.classweave_client      D  getWindowModeFromSystem  windowmode is 1
2026-03-26 18:11:42.692 30236-30236 DecorView[]             report.mem.mi.classweave_client      D  updateDecorCaptionStatus windowMode is 1
2026-03-26 18:11:42.700 30236-30236 FlutterJNI              report.mem.mi.classweave_client      D  Sending viewport metrics to the engine.
2026-03-26 18:11:42.701 30236-30236 VRI[MainActivity]       report.mem.mi.classweave_client      D  vri.reportNextDraw android.view.ViewRootImpl.performTraversals:4013 android.view.ViewRootImpl.doTraversal:2725 android.view.ViewRootImpl$TraversalRunnable.run:9812 android.view.Choreographer$CallbackRecord.run:1505 android.view.Choreographer$CallbackRecord.run:1513 
2026-03-26 18:11:42.701 30236-30236 SurfaceView             report.mem.mi.classweave_client      D  UPDATE Surface(name=SurfaceView[report.mem.mi.classweave_client/report.mem.mi.classweave_client.MainActivity])/@0xbb47e45, mIsProjectionMode = false
2026-03-26 18:11:42.702 30236-30236 VRI[MainActivity]       report.mem.mi.classweave_client      D  vri.Setup new sync id=0 syncSeqId=0
2026-03-26 18:11:42.704 30236-30264 assweave_client         report.mem.mi.classweave_client      D  MiuiProcessManagerServiceStub setSchedFifo
2026-03-26 18:11:42.704 30236-30264 MiuiProcessManagerImpl  report.mem.mi.classweave_client      I  setSchedFifo pid:30236, mode:3
2026-03-26 18:11:42.710 30236-30264 perf_hint               report.mem.mi.classweave_client      E  Session creation failed, mPreferredRateNanos: -1
2026-03-26 18:11:42.710 30236-30236 VRI[MainActivity]       report.mem.mi.classweave_client      D  vri.reportDrawFinished syncSeqId=0 android.view.ViewRootImpl.lambda$createSyncIfNeeded$4$android-view-ViewRootImpl:4081 android.view.ViewRootImpl$$ExternalSyntheticLambda2.run:6 android.os.Handler.handleCallback:942 android.os.Handler.dispatchMessage:99 android.os.Looper.loopOnce:211 
2026-03-26 18:11:42.729 30236-30236 DecorView[]             report.mem.mi.classweave_client      D  getWindowModeFromSystem  windowmode is 1
2026-03-26 18:11:42.729 30236-30236 DecorView[]             report.mem.mi.classweave_client      D  updateDecorCaptionStatus windowMode is 1
2026-03-26 18:11:42.738 30236-30236 FlutterJNI              report.mem.mi.classweave_client      D  Sending viewport metrics to the engine.
2026-03-26 18:11:42.739 30236-30236 FlutterJNI              report.mem.mi.classweave_client      D  Sending viewport metrics to the engine.
2026-03-26 18:11:42.744 30236-30236 DecorView[]             report.mem.mi.classweave_client      D  onWindowFocusChanged hasWindowFocus true
2026-03-26 18:11:42.745 30236-30236 HandWritingStubImpl     report.mem.mi.classweave_client      I  refreshLastKeyboardType: 1
2026-03-26 18:11:42.745 30236-30236 HandWritingStubImpl     report.mem.mi.classweave_client      I  getCurrentKeyboardType: 1
2026-03-26 18:11:42.761 30236-30236 HandWritingStubImpl     report.mem.mi.classweave_client      I  getCurrentKeyboardType: 1
2026-03-26 18:11:42.770 30236-30236 FlutterJNI              report.mem.mi.classweave_client      D  Sending viewport metrics to the engine.
2026-03-26 18:11:47.840 30236-30306 ProfileInstaller        report.mem.mi.classweave_client      D  Installing profile for report.mem.mi.classweave_client
2026-03-26 18:11:55.938 30236-30236 CW-BT                   report.mem.mi.classweave_client      I  Discovery finished
2026-03-26 18:11:55.938 30236-30236 CW-BT                   report.mem.mi.classweave_client      I  No bridge found, restarting discovery
2026-03-26 18:12:06.752 30236-30247 assweave_client         report.mem.mi.classweave_client      I  This is non sticky GC, maxfree is 8388608 minfree is 2097152
2026-03-26 18:12:06.752 30236-30249 System                  report.mem.mi.classweave_client      W  A resource failed to call close. 
2026-03-26 18:12:14.359 30236-30236 CW-BT                   report.mem.mi.classweave_client      I  Discovery finished
2026-03-26 18:12:14.359 30236-30236 CW-BT                   report.mem.mi.classweave_client      I  No bridge found, restarting discovery
2026-03-26 18:12:27.586 30236-30236 CW-BT                   report.mem.mi.classweave_client      I  Discovery finished
2026-03-26 18:12:27.586 30236-30236 CW-BT                   report.mem.mi.classweave_client      I  No bridge found, restarting discovery
 Client日志，还是不行
```

## Prompt 27

```text
2026-03-26 18:18:20.804 32471-32537 ProfileInstaller        report.mem.mi.classweave_client      D  Installing profile for report.mem.mi.classweave_client
2026-03-26 18:18:21.346 32471-32471 flutter                 report.mem.mi.classweave_client      I  [Nearby-Dart] connectToEndpoint: 22:22:34:30:0F:00 (current: TransportState.discovering)
2026-03-26 18:18:21.346 32471-32471 flutter                 report.mem.mi.classweave_client      I  [Nearby-Dart] State transition: TransportState.discovering -> TransportState.connecting
2026-03-26 18:18:21.347 32471-32471 flutter                 report.mem.mi.classweave_client      I  [Nearby-Dart] Starting connection state polling
2026-03-26 18:18:21.349 32471-32471 flutter                 report.mem.mi.classweave_client      I  [Session] Transport state: TransportState.connecting (phase: SessionPhase.connecting, wantConnect: true)
2026-03-26 18:18:21.362 32471-32471 CW-BT                   report.mem.mi.classweave_client      D  MethodChannel call: connectToEndpoint
2026-03-26 18:18:21.366 32471-32471 flutter                 report.mem.mi.classweave_client      I  [Nearby-Dart] State changed: state=connecting peer=22:22:34:30:0F:00
2026-03-26 18:18:21.369 32471-32471 CW-BT                   report.mem.mi.classweave_client      I  Discovery finished
2026-03-26 18:18:21.374 32471-32538 BluetoothSocket         report.mem.mi.classweave_client      D  getIDMConnectTimeMsToBt 
2026-03-26 18:18:21.374 32471-32538 BluetoothSocket         report.mem.mi.classweave_client      D  mRstricteState = false
2026-03-26 18:18:22.560 32471-32538 BluetoothSocket         report.mem.mi.classweave_client      D  startRecord connect mPfd = {ParcelFileDescriptor: java.io.FileDescriptor@dc50c4d}fd = 156
2026-03-26 18:18:22.563 32471-32538 CW-BT                   report.mem.mi.classweave_client      I  Connected to 22:22:34:30:0F:00 (ClassWeave-Bridge)
2026-03-26 18:18:22.565 32471-32471 flutter                 report.mem.mi.classweave_client      I  [Nearby-Dart] State changed: state=connected peer=22:22:34:30:0F:00
2026-03-26 18:18:22.565 32471-32471 flutter                 report.mem.mi.classweave_client      I  [Nearby-Dart] State transition: TransportState.connecting -> TransportState.connected
2026-03-26 18:18:22.565 32471-32471 flutter                 report.mem.mi.classweave_client      I  [Session] Transport state: TransportState.connected (phase: SessionPhase.connecting, wantConnect: true)
2026-03-26 18:18:23.076 32471-32471 flutter                 report.mem.mi.classweave_client      I  [Session] Sending hello (attempt 1/3)
2026-03-26 18:18:23.098 32471-32471 CW-BT                   report.mem.mi.classweave_client      D  MethodChannel call: sendData
2026-03-26 18:18:23.200 32471-32553 CW-BT                   report.mem.mi.classweave_client      D  Data received: 525 chars from 22:22:34:30:0F:00
2026-03-26 18:18:23.209 32471-32471 flutter                 report.mem.mi.classweave_client      I  [Nearby-Dart] Data received: 525 chars
2026-03-26 18:18:23.213 32471-32471 flutter                 report.mem.mi.classweave_client      I  [Nearby-Dart] Decoded envelope: kind=event domain=system action=presence.update
2026-03-26 18:18:25.109 32471-32471 flutter                 report.mem.mi.classweave_client      I  [Session] No welcome after attempt 1, retrying...
2026-03-26 18:18:26.611 32471-32471 flutter                 report.mem.mi.classweave_client      I  [Session] Sending hello (attempt 2/3)
2026-03-26 18:18:26.614 32471-32471 CW-BT                   report.mem.mi.classweave_client      D  MethodChannel call: sendData
2026-03-26 18:18:26.682 32471-32553 CW-BT                   report.mem.mi.classweave_client      D  Data received: 525 chars from 22:22:34:30:0F:00
2026-03-26 18:18:26.689 32471-32471 flutter                 report.mem.mi.classweave_client      I  [Nearby-Dart] Data received: 525 chars
2026-03-26 18:18:26.690 32471-32471 flutter                 report.mem.mi.classweave_client      I  [Nearby-Dart] Decoded envelope: kind=event domain=system action=presence.update
2026-03-26 18:18:28.623 32471-32471 flutter                 report.mem.mi.classweave_client      I  [Session] No welcome after attempt 2, retrying...
2026-03-26 18:18:30.124 32471-32471 flutter                 report.mem.mi.classweave_client      I  [Session] Sending hello (attempt 3/3)
2026-03-26 18:18:30.126 32471-32471 CW-BT                   report.mem.mi.classweave_client      D  MethodChannel call: sendData
2026-03-26 18:18:30.230 32471-32553 CW-BT                   report.mem.mi.classweave_client      D  Data received: 525 chars from 22:22:34:30:0F:00
2026-03-26 18:18:30.236 32471-32471 flutter                 report.mem.mi.classweave_client      I  [Nearby-Dart] Data received: 525 chars
2026-03-26 18:18:30.237 32471-32471 flutter                 report.mem.mi.classweave_client      I  [Nearby-Dart] Decoded envelope: kind=event domain=system action=presence.update
2026-03-26 18:18:32.136 32471-32471 flutter                 report.mem.mi.classweave_client      I  [Session] No welcome after attempt 3, retrying...
2026-03-26 18:18:32.136 32471-32471 flutter                 report.mem.mi.classweave_client      I  [Session] All hello attempts failed

加入不了 client日志
```

## Prompt 28

```text
2026-03-26 18:25:04.069 32471-5930  CW-BT                   report.mem.mi.classweave_client      E  Connection failed to 22:22:34:30:0F:00: read failed, socket might closed or timeout, read ret: -1
2026-03-26 18:25:04.071 32471-32471 flutter                 report.mem.mi.classweave_client      I  [Nearby-Dart] State changed: state=disconnected peer=22:22:34:30:0F:00
2026-03-26 18:25:04.071 32471-32471 flutter                 report.mem.mi.classweave_client      I  [Nearby-Dart] State transition: TransportState.connecting -> TransportState.disconnected
2026-03-26 18:25:04.071 32471-32471 flutter                 report.mem.mi.classweave_client      I  [Session] Transport state: TransportState.disconnected (phase: SessionPhase.connecting, wantConnect: true)
2026-03-26 18:25:04.072 32471-32471 flutter                 report.mem.mi.classweave_client      E  [ERROR:flutter/runtime/dart_vm_initializer.cc(40)] Unhandled Exception: PlatformException(CONNECTION_FAILED, read failed, socket might closed or timeout, read ret: -1, null, null)
                                                                                                    #0      StandardMethodCodec.decodeEnvelope (package:flutter/src/services/message_codecs.dart:653:7)
                                                                                                    #1      MethodChannel._invokeMethod (package:flutter/src/services/platform_channel.dart:366:18)
                                                                                                    <asynchronous suspension>
                                                                                                    #2      NearbyTransport.connectToPeer (package:classweave_client/transport/nearby_transport.dart:165:5)
                                                                                                    <asynchronous suspension>
                                                                                                    #3      SessionNotifier.connectToPeer (package:classweave_client/features/session/session_provider.dart:144:5)
                                                                                                    <asynchronous suspension>
2026-03-26 18:25:04.112 32471-5493  CW-BT                   report.mem.mi.classweave_client      I  Read loop ended for 22:22:34:30:0F:00: bt socket closed, read return: -1
2026-03-26 18:25:04.112 32471-5493  BluetoothSocket         report.mem.mi.classweave_client      D  close() this: android.bluetooth.BluetoothSocket@158db23, channel: 5, mSocketIS: android.net.LocalSocketImpl$SocketInputStream@5ac2820, mSocketOS: android.net.LocalSocketImpl$SocketOutputStream@74705d9, mSocket: android.net.LocalSocket@bdbcb9e impl:android.net.LocalSocketImpl@ed4067f fd:java.io.FileDescriptor@dbb6d8e, mSocketState: CONNECTED
2026-03-26 18:25:04.112 32471-5493  BluetoothSocket         report.mem.mi.classweave_client      D  removeChangeCallback
2026-03-26 18:25:04.112 32471-5493  BluetoothSocket         report.mem.mi.classweave_client      D  startRecord close mPfd = {ParcelFileDescriptor: java.io.FileDescriptor@dbb6d8e}fd = 144
2026-03-26 18:25:04.115 32471-32471 flutter                 report.mem.mi.classweave_client      I  [Nearby-Dart] State changed: state=disconnected peer=22:22:34:30:0F:00
2026-03-26 18:25:06.231 32471-32471 DecorView[]             report.mem.mi.classweave_client      D  getWindowModeFromSystem  windowmode is 1
2026-03-26 18:25:06.232 32471-32471 DecorView[]             report.mem.mi.classweave_client      D  updateDecorCaptionStatus windowMode is 1
2026-03-26 18:25:06.258 32471-32471 VRI[MainActivity]       report.mem.mi.classweave_client      D  vri.reportNextDraw android.view.ViewRootImpl.handleResized:2083 android.view.ViewRootImpl.-$$Nest$mhandleResized:0 android.view.ViewRootImpl$ViewRootHandler.handleMessageImpl:6167 android.view.ViewRootImpl$ViewRootHandler.handleMessage:6136 android.os.Handler.dispatchMessage:106 
2026-03-26 18:25:06.259 32471-32471 VRI[MainActivity]       report.mem.mi.classweave_client      D  vri.reportNextDraw android.view.ViewRootImpl.handleResized:2083 android.view.ViewRootImpl.-$$Nest$mhandleResized:0 android.view.ViewRootImpl$ViewRootHandler.handleMessageImpl:6167 android.view.ViewRootImpl$ViewRootHandler.handleMessage:6136 android.os.Handler.dispatchMessage:106 
2026-03-26 18:25:06.265 32471-32471 FlutterJNI              report.mem.mi.classweave_client      D  Sending viewport metrics to the engine.
2026-03-26 18:25:06.276 32471-32471 FlutterJNI              report.mem.mi.classweave_client      D  Sending viewport metrics to the engine.
2026-03-26 18:25:06.279 32471-32471 VRI[MainActivity]       report.mem.mi.classweave_client      D  vri.reportNextDraw android.view.ViewRootImpl.performTraversals:4013 android.view.ViewRootImpl.doTraversal:2725 android.view.ViewRootImpl$TraversalRunnable.run:9812 android.view.Choreographer$CallbackRecord.run:1505 android.view.Choreographer$CallbackRecord.run:1513 
2026-03-26 18:25:06.279 32471-32471 VRI[MainActivity]       report.mem.mi.classweave_client      D  vri.Setup new sync id=9 syncSeqId=1
2026-03-26 18:25:06.279 32471-32471 SurfaceSyncer           report.mem.mi.classweave_client      E  Failed to find sync for id=2
2026-03-26 18:25:06.279 32471-32471 SurfaceSyncer           report.mem.mi.classweave_client      E  Failed to find sync for id=3
2026-03-26 18:25:06.279 32471-32471 SurfaceSyncer           report.mem.mi.classweave_client      E  Failed to find sync for id=6
2026-03-26 18:25:06.279 32471-32471 SurfaceSyncer           report.mem.mi.classweave_client      E  Failed to find sync for id=7
2026-03-26 18:25:06.279 32471-32471 SurfaceSyncer           report.mem.mi.classweave_client      E  Failed to find sync for id=8
2026-03-26 18:25:06.279 32471-32471 SurfaceSyncer           report.mem.mi.classweave_client      E  Failed to find sync for id=9
2026-03-26 18:25:06.279 32471-32471 SurfaceSyncer           report.mem.mi.classweave_client      E  Failed to find sync for id=10

Android 这个老是断开什么原因，而且幻灯片无法切换。
```

## Prompt 29

```text
现在幻灯片不会跟随便换了，点击回到xx也没用
```

## Prompt 30

```text
2026-03-26 18:34:20.599 10097-11746 CW-BT                   report.mem.mi.classweave_client      I  Connection attempt 1/3 to 22:22:34:30:0F:00
2026-03-26 18:34:20.605 10097-11746 BluetoothSocket         report.mem.mi.classweave_client      D  getIDMConnectTimeMsToBt 
2026-03-26 18:34:20.605 10097-11746 BluetoothSocket         report.mem.mi.classweave_client      D  mRstricteState = false
2026-03-26 18:34:21.199 10097-11746 BluetoothSocket         report.mem.mi.classweave_client      D  startRecord connect mPfd = {ParcelFileDescriptor: java.io.FileDescriptor@217cfb3}fd = 135
2026-03-26 18:34:21.204 10097-11746 CW-BT                   report.mem.mi.classweave_client      I  Connected to 22:22:34:30:0F:00 (ClassWeave-Bridge) on attempt 1
2026-03-26 18:34:21.208 10097-10097 flutter                 report.mem.mi.classweave_client      I  [Nearby-Dart] State changed: state=connected peer=22:22:34:30:0F:00
2026-03-26 18:34:21.209 10097-10097 flutter                 report.mem.mi.classweave_client      I  [Nearby-Dart] State transition: TransportState.connecting -> TransportState.connected
2026-03-26 18:34:21.209 10097-10097 flutter                 report.mem.mi.classweave_client      I  [Session] Transport state: TransportState.connected (phase: SessionPhase.reconnecting, wantConnect: true)
2026-03-26 18:34:21.210 10097-10097 flutter                 report.mem.mi.classweave_client      I  [Reconnect] Transport connected, reconnect successful
2026-03-26 18:34:21.256 10097-10097 flutter                 report.mem.mi.classweave_client      I  [Nearby-Dart] startDiscovery
2026-03-26 18:34:21.257 10097-10097 flutter                 report.mem.mi.classweave_client      I  [Session] Transport state: TransportState.discovering (phase: SessionPhase.helloSent, wantConnect: false)
2026-03-26 18:34:21.260 10097-10097 CW-BT                   report.mem.mi.classweave_client      D  MethodChannel call: startDiscovery
2026-03-26 18:34:21.260 10097-10097 CW-BT                   report.mem.mi.classweave_client      I  startDiscovery()
2026-03-26 18:34:21.269 10097-10097 CW-BT                   report.mem.mi.classweave_client      I  >>> BONDED BRIDGE: 22:22:34:30:0F:00 name=ClassWeave-Bridge
2026-03-26 18:34:21.275 10097-10097 CW-BT                   report.mem.mi.classweave_client      I  BT Discovery started
2026-03-26 18:34:21.276 10097-10097 flutter                 report.mem.mi.classweave_client      I  [Nearby-Dart] Endpoint found: ClassWeave-Bridge (22:22:34:30:0F:00)
2026-03-26 18:34:21.948 10097-10097 CW-BT                   report.mem.mi.classweave_client      I  >>> DEVICE FOUND: 22:22:34:30:0F:00 name=ClassWeave-Bridge
2026-03-26 18:34:21.949 10097-10097 flutter                 report.mem.mi.classweave_client      I  [Nearby-Dart] Endpoint found: ClassWeave-Bridge (22:22:34:30:0F:00)
2026-03-26 18:34:22.038 10097-11747 CW-BT                   report.mem.mi.classweave_client      D  Data received: 406 chars from 22:22:34:30:0F:00
2026-03-26 18:34:22.046 10097-10097 flutter                 report.mem.mi.classweave_client      I  [Nearby-Dart] Data received: 406 chars
2026-03-26 18:34:22.047 10097-10097 flutter                 report.mem.mi.classweave_client      I  [Nearby-Dart] Decoded envelope: kind=event domain=deck action=danmaku.send
2026-03-26 18:34:34.539 10097-10097 CW-BT                   report.mem.mi.classweave_client      I  Discovery finished

安卓端又自己断开了，iOS和安卓全部不跟随PPT切换了，安卓段PPT下发送弹幕弹出窗位置错乱。
```

## Prompt 31

```text
2026-03-26 18:42:22.194 12438-12438 BluetoothSocket         report.mem.mi.classweave_client      D  close() this: android.bluetooth.BluetoothSocket@749143b, channel: 5, mSocketIS: android.net.LocalSocketImpl$SocketInputStream@ee9c758, mSocketOS: android.net.LocalSocketImpl$SocketOutputStream@a56e0b1, mSocket: android.net.LocalSocket@959c996 impl:android.net.LocalSocketImpl@6aab917 fd:java.io.FileDescriptor@4402186, mSocketState: CONNECTED
2026-03-26 18:42:22.194 12438-12438 BluetoothSocket         report.mem.mi.classweave_client      D  removeChangeCallback
2026-03-26 18:42:22.195 12438-12438 BluetoothSocket         report.mem.mi.classweave_client      D  startRecord close mPfd = {ParcelFileDescriptor: java.io.FileDescriptor@4402186}fd = 138
2026-03-26 18:42:22.195 12438-13337 CW-BT                   report.mem.mi.classweave_client      I  Read loop ended for 22:22:34:30:0F:00: bt socket closed, read return: -1
2026-03-26 18:42:22.195 12438-13337 BluetoothSocket         report.mem.mi.classweave_client      D  close() this: android.bluetooth.BluetoothSocket@749143b, channel: 5, mSocketIS: android.net.LocalSocketImpl$SocketInputStream@ee9c758, mSocketOS: android.net.LocalSocketImpl$SocketOutputStream@a56e0b1, mSocket: null, mSocketState: CLOSED
2026-03-26 18:42:22.204 12438-12438 CW-BT                   report.mem.mi.classweave_client      I  Disconnected and cleaned up
```

## Prompt 32

```text
026-03-26 18:42:05.180  8884-8919  ClassWeave...:BT-RFCOMM com.classweave.bridge                D  RX ← BT [E0:CC:F8:60:3C:75] DECK.danmaku.send
2026-03-26 18:42:05.191  8884-8918  ClassWeaveBridge:USB    com.classweave.bridge                D  RX ← DECK.danmaku.send [33340957]
2026-03-26 18:42:05.191  8884-8884  ClassWeaveBridge:USB    com.classweave.bridge                D  TX → DECK.danmaku.send [a357eebc]
2026-03-26 18:42:05.192  8884-8884  ClassWeaveBridge:FWD    com.classweave.bridge                D  ↑ Upstream: DECK.danmaku.send from android_ef455257-5154-48a9-bf7d-3d0b1be6f6d3
2026-03-26 18:42:05.195  8884-8884  ClassWeaveBridge:FWD    com.classweave.bridge                D  ↓ Broadcast DECK.danmaku.send → 1 android clients
2026-03-26 18:42:07.890  8884-8884  ClassWeaveBridge:USB    com.classweave.bridge                D  TX → SYSTEM.heartbeat.ping [2b8f4c5a]
2026-03-26 18:42:07.932  8884-8919  ClassWeave...:BT-RFCOMM com.classweave.bridge                D  RX ← BT [E0:CC:F8:60:3C:75] SYSTEM.heartbeat.ping
2026-03-26 18:42:07.960  8884-8918  ClassWeaveBridge:USB    com.classweave.bridge                D  RX ← SYSTEM.heartbeat.pong [B512B103]
2026-03-26 18:42:07.963  8884-8884  ClassWeaveBridge:USB    com.classweave.bridge                D  TX → SYSTEM.heartbeat.ping [13e15af5]
2026-03-26 18:42:07.964  8884-8884  ClassWeaveBridge:FWD    com.classweave.bridge                D  ↑ Upstream: SYSTEM.heartbeat.ping from android_ef455257-5154-48a9-bf7d-3d0b1be6f6d3
2026-03-26 18:42:07.965  8884-8884  ClassWeave...ge:SESSION com.classweave.bridge                D  Heartbeat pong received
2026-03-26 18:42:22.904  8884-8884  ClassWeaveBridge:USB    com.classweave.bridge                D  TX → SYSTEM.bridge.status [f6094ac9]
2026-03-26 18:42:22.907  8884-8884  ClassWeaveBridge:USB    com.classweave.bridge                D  TX → SYSTEM.heartbeat.ping [15231cc6]
2026-03-26 18:42:23.106  8884-8919  ClassWeave...:BT-RFCOMM com.classweave.bridge                D  Read error from E0:CC:F8:60:3C:75: bt socket closed, read return: -1
2026-03-26 18:42:23.108  8884-8919  BluetoothSocket         com.classweave.bridge                D  close() this: android.bluetooth.BluetoothSocket@2bca9b1, channel: 5, mSocketIS: android.net.LocalSocketImpl$SocketInputStream@5ee5e96, mSocketOS: android.net.LocalSocketImpl$SocketOutputStream@5542a17mSocket: android.net.LocalSocket@e731e04 impl:android.net.LocalSocketImpl@5412fed fd:java.io.FileDescriptor@7a9ce22, mSocketState: CONNECTED
2026-03-26 18:42:23.109  8884-8919  ClassWeave...:BT-RFCOMM com.classweave.bridge                D  Client disconnected: E0:CC:F8:60:3C:75 (2396849446的Mi 10) — remaining=0
2026-03-26 18:42:23.111  8884-8884  ClassWeave...ge:SESSION com.classweave.bridge                D  Android device removed: android_ef455257-5154-48a9-bf7d-3d0b1be6f6d3
2026-03-26 18:42:25.203  8884-8920  ClassWeave...:BT-RFCOMM com.classweave.bridge                D  Client connected: E0:CC:F8:60:3C:75 (2396849446的Mi 10)
2026-03-26 18:42:25.204  8884-8884  ClassWeave...ge:SESSION com.classweave.bridge                D  Android BT client connected: E0:CC:F8:60:3C:75 (2396849446的Mi 10)
2026-03-26 18:42:37.924  8884-8884  ClassWeaveBridge:USB    com.classweave.bridge                D  TX → SYSTEM.heartbeat.ping [1f2d7477]
2026-03-26 18:42:52.924  8884-8884  ClassWeaveBridge:USB    com.classweave.bridge                D  TX → SYSTEM.bridge.status [b8cc0f98]
2026-03-26 18:42:52.927  8884-8884  ClassWeaveBridge:USB    com.classweave.bridge                D  TX → SYSTEM.heartbeat.ping [3251b71e]
2026-03-26 18:43:07.945  8884-8884  ClassWeaveBridge:USB    com.classweave.bridge                D  TX → SYSTEM.heartbeat.ping [1fe9d88a]
2026-03-26 18:43:22.944  8884-8884  ClassWeaveBridge:USB    com.classweave.bridge                D  TX → SYSTEM.bridge.status [b49ebab4]
2026-03-26 18:43:22.947  8884-8884  ClassWeaveBridge:USB    com.classweave.bridge                D  TX → SYSTEM.heartbeat.ping [f207f1dc]
2026-03-26 18:43:37.965  8884-8884  ClassWeaveBridge:USB    com.classweave.bridge                D  TX → SYSTEM.heartbeat.ping [b6110ab9]
2026-03-26 18:43:52.962  8884-8884  ClassWeaveBridge:USB    com.classweave.bridge                D  TX → SYSTEM.bridge.status [39787dcd]
2026-03-26 18:43:52.977  8884-8884  ClassWeaveBridge:USB    com.classweave.bridge                D  TX → SYSTEM.heartbeat.ping [d904609a]
```

## Prompt 33

```text
播放的时候，无论iOS还是安卓端都不会切换幻灯片，而是会显示回到xxx。说明消息是成功的，但是页面没有切换。
```

## Prompt 34

```text
安卓播放时候全屏，不要显示顶部手机状态栏（现在有一层遮罩）。播放时也不要自动息屏
```

## Prompt 35

```text
PDF显示不会切换，下面页数已经切换了。
安卓顶部显示了mac地址，应该是Room名称。
客户端顶部丢失返回按钮
```

## Prompt 36

```text
PDF 还是不切换，请检查。
```

## Prompt 37

```text
好了，但是现在不能手动切换前后了，能恢复这个逻辑吗
```

## Prompt 38

```text
iPad 的白板有点问题，显示出了屏幕范围，是不是比例不对。
```
