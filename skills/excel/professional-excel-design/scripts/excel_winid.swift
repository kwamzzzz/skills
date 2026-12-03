import CoreGraphics
let opts = CGWindowListOption(arrayLiteral: .optionAll)
let list = CGWindowListCopyWindowInfo(opts, kCGNullWindowID) as! [[String: Any]]
for w in list {
  if let o = w["kCGWindowOwnerName"] as? String, o == "Microsoft Excel",
     let n = w["kCGWindowName"] as? String, n.contains(CommandLine.arguments[1]),
     let l = w["kCGWindowLayer"] as? Int, l == 0 {
    print(w["kCGWindowNumber"]!); break
  }
}
