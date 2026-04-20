---
title: "classweave bridge usb and nearby connection"
date: 2026-03-26
scope: bridge
phase: 02-protocol
source: specstory
prompts: 10
---

# classweave bridge usb and nearby connection

> 来源：`specstory`　·　共 10 条用户提示词。 已按照仓库脱敏规则去除路径 / 凭据 / 邮箱 / 手机号等敏感信息。

## Prompt 1

```text
检查目前@classweave-bridge 是否可以通过USB网桥使用Nearby Connection 连接的Android app双向转发消息给host。如果还有问题，请给我一个计划完成Bridge
```

## Prompt 2

```text
继续
```

## Prompt 3

```text
不行 一直连接失败。修复Bridge或者Host端。
```

## Prompt 4

```text
优化Bridge界面布局我们是横版的APP
```

## Prompt 5

```text
ViewBridge to RemoteViewService Terminated: Error Domain=com.apple.ViewBridge Code=18 "(null)" UserInfo={com.apple.ViewBridge.error.hint=this process disconnected remote view controller -- benign unless unexpected, com.apple.ViewBridge.error.description=NSViewBridgeErrorCanceled}

Host报错。
```

## Prompt 6

```text
报错 USB Connection failed: fialed to connect to / 127.0.0.1 port 9000 from 127.0.0.1 port:48170 after 5000ms: isConnected failed: ECONNREFUSED connection refused
```

## Prompt 7

```text
List of devices attached
4806d1ef33391264	device
emulator-5554	device
```

## Prompt 8

```text
可以了 能否将 adb reverse tcp:9000 tcp:9000 内嵌进 Host，并且自动识别是哪个设备。
```

## Prompt 9

```text
Expression is 'async' but is not marked with 'await'

 // MARK: - Core Logic

    private func setupTunnel() {
        guard let adb = adbPath else { return }

        Task.detached { [port, weak self] in
            let serial = Self.pickBridgeDevice(adb: adb)
            await MainActor.run {
                guard let self else { return }
```

## Prompt 10

```text
安卓通过bridge连接的，会显示在最近断开里面。
在线人数需要去除断开和Bridge设备。
```
