// Renders the orange terminal banner into a GitHub-safe animated GIF.
// Run `python3 scripts/render_assets.py` before this script.
import AppKit
import ImageIO
import UniformTypeIdentifiers

let root = URL(fileURLWithPath: #filePath).deletingLastPathComponent().deletingLastPathComponent()
let assets = root.appendingPathComponent("assets/readme")
let source = assets.appendingPathComponent("header-base.svg")
let target = assets.appendingPathComponent("header@2x.gif")
guard let image = NSImage(contentsOf: source),
      let destination = CGImageDestinationCreateWithURL(target as CFURL, UTType.gif.identifier as CFString, 144, nil) else {
    fatalError("Could not open banner artwork or GIF destination")
}

let phrases = [
    "building ideas into working products",
    "exploring the whole stack",
    "turning ideas into useful tools",
]
let size = NSSize(width: 1760, height: 480)
let font = NSFont.monospacedSystemFont(ofSize: 25, weight: .medium)
let ink = NSColor(calibratedRed: 0.88, green: 0.85, blue: 0.83, alpha: 1)
let coral = NSColor(calibratedRed: 1, green: 0.565, blue: 0.435, alpha: 1)
let paragraph = NSMutableParagraphStyle()
paragraph.lineBreakMode = .byClipping
let textStyle: [NSAttributedString.Key: Any] = [.font: font, .foregroundColor: ink, .paragraphStyle: paragraph]
let promptStyle: [NSAttributedString.Key: Any] = [.font: font, .foregroundColor: coral]
let frameDelay: [CFString: Any] = [kCGImagePropertyGIFDelayTime: 0.09]
let frameProperties: [CFString: Any] = [kCGImagePropertyGIFDictionary: frameDelay]
let gifProperties: [CFString: Any] = [kCGImagePropertyGIFDictionary: [kCGImagePropertyGIFLoopCount: 0]]
CGImageDestinationSetProperties(destination, gifProperties as CFDictionary)

for phrase in phrases {
    let letters = Array(phrase)
    for tick in 0..<48 {
        let count: Int
        if tick < 25 {
            count = min(letters.count, Int((Double(tick + 1) * Double(letters.count) / 25).rounded()))
        } else if tick < 40 {
            count = letters.count
        } else if tick < 46 {
            count = max(0, Int((Double(46 - tick) * Double(letters.count) / 6).rounded()))
        } else {
            count = 0
        }
        let visible = String(letters.prefix(count))
        guard let bitmap = NSBitmapImageRep(bitmapDataPlanes: nil, pixelsWide: 1760, pixelsHigh: 480,
                                              bitsPerSample: 8, samplesPerPixel: 4, hasAlpha: true,
                                              isPlanar: false, colorSpaceName: .deviceRGB,
                                              bytesPerRow: 0, bitsPerPixel: 0),
              let context = NSGraphicsContext(bitmapImageRep: bitmap) else { fatalError("Bitmap allocation failed") }
        NSGraphicsContext.saveGraphicsState()
        NSGraphicsContext.current = context
        image.draw(in: NSRect(origin: .zero, size: size))
        NSAttributedString(string: "$", attributes: promptStyle).draw(at: NSPoint(x: 134, y: 115))
        let line = NSAttributedString(string: visible, attributes: textStyle)
        line.draw(at: NSPoint(x: 166, y: 115))
        if tick < 25 || tick % 8 < 6 {
            coral.setFill()
            let cursor = NSRect(x: 170 + line.size().width, y: 114, width: 8, height: 27)
            NSBezierPath(roundedRect: cursor, xRadius: 2, yRadius: 2).fill()
        }
        NSGraphicsContext.restoreGraphicsState()
        guard let frame = bitmap.cgImage else { fatalError("Could not render GIF frame") }
        CGImageDestinationAddImage(destination, frame, frameProperties as CFDictionary)
    }
}
guard CGImageDestinationFinalize(destination) else { fatalError("GIF export failed") }
print("Rendered \(target.path)")
