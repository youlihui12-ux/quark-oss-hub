import AppKit
import Foundation

func makeBitmap(_ w: Int, _ h: Int) -> (NSBitmapImageRep, CGContext) {
    let rep = NSBitmapImageRep(
        bitmapDataPlanes: nil, pixelsWide: w, pixelsHigh: h,
        bitsPerSample: 8, samplesPerPixel: 4, hasAlpha: true, isPlanar: false,
        colorSpaceName: .deviceRGB, bytesPerRow: 0, bitsPerPixel: 0
    )!
    NSGraphicsContext.saveGraphicsState()
    let raw = NSGraphicsContext(bitmapImageRep: rep)!
    let cg = raw.cgContext
    cg.translateBy(x: 0, y: CGFloat(h))
    cg.scaleBy(x: 1, y: -1)
    NSGraphicsContext.current = NSGraphicsContext(cgContext: cg, flipped: true)
    return (rep, cg)
}

func saveRep(_ rep: NSBitmapImageRep, to path: String) {
    NSGraphicsContext.restoreGraphicsState()
    let data = rep.representation(using: .png, properties: [:])!
    try! data.write(to: URL(fileURLWithPath: path))
    print("Rendered: \(path)")
}

func renderXianyuCover(
    outPath: String,
    darkTheme: Bool,
    bg1: NSColor,
    bg2: NSColor,
    accent: NSColor,
    topTag: String,
    title1: String,
    title2: String,
    bullets: [String],
    cornerBadge: String,
    footer: String
) {
    let w = 1080, h = 1080
    let (rep, cg) = makeBitmap(w, h)

    let grad = CGGradient(colorsSpace: CGColorSpaceCreateDeviceRGB(), colors: [bg1.cgColor, bg2.cgColor] as CFArray, locations: [0, 1])!
    cg.drawLinearGradient(grad, start: CGPoint(x: 0, y: 0), end: CGPoint(x: w, y: h), options: [])

    // Subtle geometric accent
    (darkTheme ? NSColor.white.withAlphaComponent(0.06) : NSColor(calibratedRed: 0.15, green: 0.39, blue: 0.92, alpha: 0.06)).setFill()
    NSBezierPath(ovalIn: NSRect(x: 720, y: -120, width: 460, height: 460)).fill()
    NSBezierPath(ovalIn: NSRect(x: -140, y: 740, width: 420, height: 420)).fill()

    // Top-left compliance tag
    let tagRect = NSRect(x: 68, y: 66, width: 420, height: 56)
    accent.setFill()
    NSBezierPath(roundedRect: tagRect, xRadius: 28, yRadius: 28).fill()
    let pCenter = NSMutableParagraphStyle()
    pCenter.alignment = .center
    (topTag as NSString).draw(
        in: NSRect(x: 68, y: 77, width: 420, height: 42),
        withAttributes: [
            .font: NSFont(name: "PingFangSC-Semibold", size: 26) ?? NSFont.boldSystemFont(ofSize: 26),
            .foregroundColor: darkTheme ? NSColor(calibratedRed: 0.06, green: 0.09, blue: 0.16, alpha: 1) : NSColor.white,
            .paragraphStyle: pCenter
        ]
    )

    // Top-right 24H auto-ship red pill (proven high-CTR Xianyu hook)
    let shipRect = NSRect(x: 748, y: 66, width: 264, height: 56)
    NSColor(calibratedRed: 0.88, green: 0.11, blue: 0.28, alpha: 1.0).setFill()
    NSBezierPath(roundedRect: shipRect, xRadius: 28, yRadius: 28).fill()
    (cornerBadge as NSString).draw(
        in: NSRect(x: 748, y: 77, width: 264, height: 42),
        withAttributes: [
            .font: NSFont(name: "PingFangSC-Semibold", size: 25) ?? NSFont.boldSystemFont(ofSize: 25),
            .foregroundColor: NSColor.white,
            .paragraphStyle: pCenter
        ]
    )

    // Main title
    let primaryText = darkTheme ? NSColor.white : NSColor(calibratedRed: 0.06, green: 0.09, blue: 0.16, alpha: 1)
    let subText = darkTheme ? NSColor(calibratedRed: 0.38, green: 0.85, blue: 0.99, alpha: 1) : NSColor(calibratedRed: 0.12, green: 0.32, blue: 0.85, alpha: 1)

    (title1 as NSString).draw(
        in: NSRect(x: 68, y: 166, width: 944, height: 96),
        withAttributes: [
            .font: NSFont(name: "PingFangSC-Semibold", size: 66) ?? NSFont.boldSystemFont(ofSize: 66),
            .foregroundColor: primaryText
        ]
    )
    (title2 as NSString).draw(
        in: NSRect(x: 68, y: 266, width: 944, height: 76),
        withAttributes: [
            .font: NSFont(name: "PingFangSC-Semibold", size: 46) ?? NSFont.boldSystemFont(ofSize: 46),
            .foregroundColor: subText
        ]
    )

    // Checklist box
    let boxRect = NSRect(x: 68, y: 372, width: 944, height: 470)
    (darkTheme ? NSColor(calibratedRed: 0.05, green: 0.08, blue: 0.15, alpha: 0.55) : NSColor.white).setFill()
    let boxPath = NSBezierPath(roundedRect: boxRect, xRadius: 28, yRadius: 28)
    boxPath.fill()
    (darkTheme ? NSColor.white.withAlphaComponent(0.22) : NSColor(calibratedRed: 0.78, green: 0.85, blue: 0.96, alpha: 1)).setStroke()
    boxPath.lineWidth = 2.5
    boxPath.stroke()

    let bStyle = NSMutableParagraphStyle()
    bStyle.lineSpacing = 8
    let bColor = darkTheme ? NSColor(calibratedRed: 0.95, green: 0.98, blue: 1, alpha: 1) : NSColor(calibratedRed: 0.12, green: 0.16, blue: 0.23, alpha: 1)
    for (i, line) in bullets.enumerated() {
        let y = 414 + i * 102
        (line as NSString).draw(
            in: NSRect(x: 104, y: y, width: 872, height: 84),
            withAttributes: [
                .font: NSFont(name: "PingFangSC-Medium", size: 34) ?? NSFont.systemFont(ofSize: 34, weight: .medium),
                .foregroundColor: bColor,
                .paragraphStyle: bStyle
            ]
        )
    }

    // Bottom conversion bar
    let footRect = NSRect(x: 68, y: 888, width: 944, height: 122)
    (darkTheme ? NSColor.white : NSColor(calibratedRed: 0.06, green: 0.09, blue: 0.16, alpha: 1)).setFill()
    NSBezierPath(roundedRect: footRect, xRadius: 24, yRadius: 24).fill()
    (footer as NSString).draw(
        in: NSRect(x: 88, y: 924, width: 904, height: 56),
        withAttributes: [
            .font: NSFont(name: "PingFangSC-Semibold", size: 34) ?? NSFont.boldSystemFont(ofSize: 34),
            .foregroundColor: darkTheme ? NSColor(calibratedRed: 0.06, green: 0.09, blue: 0.16, alpha: 1) : NSColor.white,
            .paragraphStyle: pCenter
        ]
    )

    saveRep(rep, to: outPath)
}

func renderNoticeSlide(outPath: String) {
    let w = 1080, h = 1080
    let (rep, cg) = makeBitmap(w, h)
    let grad = CGGradient(
        colorsSpace: CGColorSpaceCreateDeviceRGB(),
        colors: [
            NSColor(calibratedRed: 0.94, green: 0.97, blue: 1.0, alpha: 1).cgColor,
            NSColor(calibratedRed: 0.86, green: 0.92, blue: 1.0, alpha: 1).cgColor
        ] as CFArray,
        locations: [0, 1]
    )!
    cg.drawLinearGradient(grad, start: CGPoint(x: 0, y: 0), end: CGPoint(x: w, y: h), options: [])

    let pCenter = NSMutableParagraphStyle()
    pCenter.alignment = .center
    ("拍前须知 · 开源合规声明" as NSString).draw(
        in: NSRect(x: 68, y: 74, width: 944, height: 84),
        withAttributes: [
            .font: NSFont(name: "PingFangSC-Semibold", size: 60) ?? NSFont.boldSystemFont(ofSize: 60),
            .foregroundColor: NSColor(calibratedRed: 0.09, green: 0.25, blue: 0.65, alpha: 1),
            .paragraphStyle: pCenter
        ]
    )

    let card = NSRect(x: 68, y: 196, width: 944, height: 790)
    NSColor.white.setFill()
    let path = NSBezierPath(roundedRect: card, xRadius: 30, yRadius: 30)
    path.fill()

    let rules = [
        "1. 合规说明：所整理工具均为 GitHub 公开合法开源软件，遵循原作者开源协议，无破解、无流氓捆绑。",
        "2. 费用说明：标价仅代表版本筛选、国内高速镜像整理、中文选包与避坑指南的人工整理服务费，非软件本身售卖价。",
        "3. 发货方式：拍下后通过在线数字交付通道秒发（支持夸克 / UC 双高速镜像），无需加任何外部好友。",
        "4. 售后提醒：数字整理资料具有可复制性，拍前请确认系统版本（Win / Mac），如有下载疑问直接聊一聊沟通。"
    ]
    let style = NSMutableParagraphStyle()
    style.lineSpacing = 12
    for (i, r) in rules.enumerated() {
        (r as NSString).draw(
            in: NSRect(x: 112, y: 248 + i * 176, width: 856, height: 156),
            withAttributes: [
                .font: NSFont(name: "PingFangSC-Medium", size: 32) ?? NSFont.systemFont(ofSize: 32),
                .foregroundColor: NSColor(calibratedRed: 0.15, green: 0.20, blue: 0.29, alpha: 1),
                .paragraphStyle: style
            ]
        )
    }

    saveRep(rep, to: outPath)
}

let outDir = CommandLine.arguments.count > 1 ? CommandLine.arguments[1] : "."

// Cover 1: Dark tech poster (matches 888~1406 wants AI local suite benchmark)
renderXianyuCover(
    outPath: "\(outDir)/xy-01-ai-suite.png",
    darkTheme: true,
    bg1: NSColor(calibratedRed: 0.06, green: 0.09, blue: 0.16, alpha: 1),
    bg2: NSColor(calibratedRed: 0.12, green: 0.23, blue: 0.54, alpha: 1),
    accent: NSColor(calibratedRed: 0.99, green: 0.88, blue: 0.28, alpha: 1),
    topTag: "开源 · 合法 · 零二次收费",
    title1: "AI 大模型本地部署全家桶",
    title2: "Ollama + Cherry Studio 离线整理",
    bullets: [
        "✅ 2026 精选开源 AI 客户端与中文部署指南",
        "✅ 支持 Windows / Mac 离线运行，保护隐私",
        "✅ 告别海外直连超时，国内高速镜像秒存",
        "✅ 附小白选包与常见问题排查图文清单"
    ],
    cornerBadge: "24H 拍下秒发",
    footer: "夸克 + UC 双高速通道交付 · 无需加好友直接拍"
)

// Cover 2: Dark purple/indigo poster (matches 1659 wants ComfyUI benchmark)
renderXianyuCover(
    outPath: "\(outDir)/xy-02-comfyui.png",
    darkTheme: true,
    bg1: NSColor(calibratedRed: 0.18, green: 0.06, blue: 0.36, alpha: 1),
    bg2: NSColor(calibratedRed: 0.33, green: 0.14, blue: 0.68, alpha: 1),
    accent: NSColor(calibratedRed: 0.99, green: 0.88, blue: 0.28, alpha: 1),
    topTag: "2026 开源 AI 绘图整理包",
    title1: "ComfyUI 工作流与部署合集",
    title2: "含 Upscayl AI 无损高清放大神器",
    bullets: [
        "✅ 开源节点式 AI 绘图部署指南与避坑清单",
        "✅ 附赠 Upscayl 离线 AI 老照片无损放大",
        "✅ 合法开源原版同步，无流氓捆绑广告",
        "✅ 目录持续同步更新，买一次省去全网翻找"
    ],
    cornerBadge: "24H 拍下秒发",
    footer: "夸克 + UC 双通道秒发 · 标价仅为整理服务费"
)

// Cover 3: Clean light-blue SaaS card (matches 121 wants Umi-OCR benchmark)
renderXianyuCover(
    outPath: "\(outDir)/xy-03-umi-ocr.png",
    darkTheme: false,
    bg1: NSColor(calibratedRed: 0.94, green: 0.97, blue: 1.0, alpha: 1),
    bg2: NSColor(calibratedRed: 0.84, green: 0.92, blue: 1.0, alpha: 1),
    accent: NSColor(calibratedRed: 0.15, green: 0.39, blue: 0.92, alpha: 1),
    topTag: "开源免费 · 离线多场景",
    title1: "Umi-OCR 离线文字识别神器",
    title2: "截图批量转字 + 扫描 PDF 提取",
    bullets: [
        "✅ 100% 本地离线运行，合同论文不上传云端",
        "✅ 无限次免费识别，告别每天 3 次免费限制",
        "✅ 扫描版 PDF 一键转可复制可搜索双层 PDF",
        "✅ 解压即用免配环境，附详细选包避坑教程"
    ],
    cornerBadge: "拍下秒发",
    footer: "夸克 + UC 双盘高速交付 · 附赠开源办公效率合集"
)

// Cover 4: Deep emerald all-in-one PC essentials pack
renderXianyuCover(
    outPath: "\(outDir)/xy-04-oss-pack.png",
    darkTheme: true,
    bg1: NSColor(calibratedRed: 0.02, green: 0.28, blue: 0.22, alpha: 1),
    bg2: NSColor(calibratedRed: 0.06, green: 0.46, blue: 0.42, alpha: 1),
    accent: NSColor(calibratedRed: 0.99, green: 0.88, blue: 0.28, alpha: 1),
    topTag: "2026 新电脑装机必备 · 14 款",
    title1: "无广告开源装机神器总合集",
    title2: "远控 / 互传 / 剪辑 / 办公一站配齐",
    bullets: [
        "✅ RustDesk 开源远控 + LocalSend 跨平台互传",
        "✅ LosslessCut 无损剪辑 + OBS 无水印录屏",
        "✅ ONLYOFFICE 开源办公 + 思源笔记 + Motrix",
        "✅ 全部 GitHub 高星官方原版，Win / Mac 通用"
    ],
    cornerBadge: "24H 秒发",
    footer: "夸克 + UC 双通道永久免密 · 含完整图文教程"
)

// Slide 3: Universal legal disclaimer & pre-purchase notice
renderNoticeSlide(outPath: "\(outDir)/xy-notice-slide3.png")
