# Windows Agent 扩展动作一览

## 窗口管理
- ListWindows / ActivateWindow / MinimizeWindow / CloseWindowByTitle / MoveResizeWindow

## 剪贴板
- GetClipboardText / SetClipboardText / SaveClipboardImage

## 截屏
- CaptureScreenshot / CaptureActiveWindow / CaptureRegion（优先 mss/PIL，回退 PrintScreen+剪贴板）

## 系统信息与进程
- GetSystemInfo / GetProcesses / KillProcessByName（敏感操作带确认）

## 网络与系统开关
- ToggleWiFi / ToggleBluetooth / SetPowerPlan（部分操作需管理员或设备支持）

## 通知与提醒
- ShowToast（win10toast 回退 WScript）/ ScheduleReminder

## 归档与清理
- ZipFiles / UnzipFile / CleanDownloadsOlderThan

## Office（可选）
- OpenWord / OpenExcel / ExportWordToPDF（需安装 Microsoft Office）

## 音频设备（可选）
- ListAudioDevices / SetDefaultAudioDevice（需安装 nircmd）

## 依赖与回退
- 必需：pywin32, psutil
- 可选：mss, Pillow, win10toast, nircmd（外部工具）
- 缺少可选依赖时给出提示并回退到保守实现

