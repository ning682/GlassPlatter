# GlassPlatter

A glass-only UIKit view extracted from the hosted platter in 27TabBar 0.2.50 (`ning682/27TabBar`, commit `7927c3c566f979fc8a33e4cfabfb50810c6d3ee9`). It has no tabs, icons, selection capsule, touch handling, hooks, or Metal renderer. It preserves the current hosted bar's fixed light `systemChromeMaterialLight` blur, independent light/dark tint, anti-aliased rim and subtle rasterized shadow. This is a live blur, not a static image. The 27TabBar project is not modified.

## Use

Add this folder as a local Swift package to an iOS 16+ UIKit project, or include `Sources/GlassPlatter/GlassPlatterView.swift` directly in the target. For the original hosted bar appearance, use a 63 pt high, capsule-shaped frame. Its width and position are controlled by the parent; the view does not follow or alter a tab bar.

```swift
import GlassPlatter

let glass = GlassPlatterView(frame: CGRect(x: 18, y: 0, width: 320, height: 63))
container.addSubview(glass)
```

Put content in a sibling view above the glass, or let the view act as a purely visual overlay: `isUserInteractionEnabled` is false. The shadow extends past its frame, so do not clip the parent if you want it visible. Light/dark changes follow the containing trait environment. The original bar's hosted platter uses iOS 27-style rim/shadow constants; this standalone view intentionally does not include its selection surface or any page capture.

The included Apache-2.0 LICENSE and NOTICE retain the provenance of the copied rim/shadow routines. No device build or visual verification has been performed in the Linux workspace.
