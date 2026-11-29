// swift-tools-version: 5.9
import PackageDescription

let package = Package(
    name: "GlassPlatter",
    platforms: [.iOS(.v16)],
    products: [.library(name: "GlassPlatter", targets: ["GlassPlatter"])],
    targets: [.target(name: "GlassPlatter")]
)
