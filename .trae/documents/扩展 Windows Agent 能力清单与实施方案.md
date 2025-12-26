## 新增动作类别
1. 窗口管理
- `ListWindows`：列出可见窗口标题与句柄
- `ActivateWindow`：按标题激活前台窗口
- `MinimizeWindow` / `CloseWindowByTitle`：最小化/关闭指定窗口
- `MoveResizeWindow`：移动/调整窗口大小（支持多显示器坐标）

2. 剪贴板
- `GetClipboardText` / `SetClipboardText`：读/写文本
- `GetClipboardImage` / `SaveClipboardImage`：读取图像并保存到文件

3. 截屏与录屏
- `CaptureScreenshot`：整屏截图到指定路径（优先 `mss`，回退 `PrintScreen+保存`）
- `CaptureActiveWindow` / `CaptureRegion`：前台窗口或区域截图
- `StartScreenRecording` / `StopScreenRecording`：可选（检测到 `ffmpeg` 时启用；否则给出提示）

4. 系统信息与进程
- `GetSystemInfo`：CPU/内存/磁盘占用与版本信息
- `GetProcesses`：列出进程（name/pid）
- `KillProcessByName`：按名称结束进程（带确认）
- `GetDiskUsage`：各盘符容量与剩余

5. 网络与系统开关
- `ToggleWiFi`：启/停 Wi‑Fi（`netsh`/PowerShell，需要管理员权限）
- `ToggleBluetooth`：启/停蓝牙（PowerShell，可选，不同设备支持度提示）
- `SetPowerPlan`：切换电源计划（高性能/平衡/节能）
- `SetNightLight`：夜间模式开关（可选，提示支持差异）

6. 通知与提醒
- `ShowToast`：系统通知气泡（优先 `win10toast`，回退 `WScript.Shell` 弹框）
- `ScheduleReminder`：在指定时间显示提醒（简单定时器）

7. 下载与归档
- `CleanDownloadsOlderThan`：清理下载目录中超过 N 天的文件
- `ZipFiles` / `UnzipFile`：压缩/解压（`zipfile`/`shutil`）
- `SaveClipboardTextToFile`：把剪贴板文本落盘

8. Office 集成（可选）
- `OpenWord`/`OpenExcel`：打开并保存文档（COM），可选 `ExportToPDF`

9. 音频设备（可选）
- `ListAudioDevices` / `SetDefaultAudioDevice`：列出并切换默认输出设备（若检测到 `nircmd` 或第三方库则启用）

## 技术实现
- 复用现有 `ActionHandler`，在 `handlers` 映射里新增上述动作；继续使用 `get_action_param` 与 `normalize_path` 做参数与路径统一
- 窗口管理：`pywin32` 的 `win32gui/win32con` 枚举与前台激活；移动/缩放用 `MoveWindow`
- 截屏：优先 `mss`（轻量、稳定），否则使用 `PrintScreen` + 剪贴板图像保存
- 剪贴板：`win32clipboard` / `PIL`（如可用）处理图像；无 PIL 时给出保存受限提示
- 系统信息与进程：`psutil` 获取指标与进程列表
- 网络与系统开关：`subprocess` 执行 `netsh`、PowerShell 命令，需要时提示管理员权限
- 通知：`win10toast` 优先，回退 `WScript.Shell.Popup`
- 归档：`zipfile` 与 `shutil.make_archive`
- Office：`win32com.client` 自动化，若未安装 Office 则提示不可用

## 依赖策略
- 默认依赖保持精简：继续使用 `pywin32`、`psutil`
- 可选依赖：`mss`（截图）、`win10toast`（通知）、`Pillow`（剪贴板图像）
- 检测不到依赖时给出功能回退或可安装提示，不中断其它动作

## 安全与确认
- 对文件删除、进程结束、网络开关等敏感动作统一走 `confirmation_callback`
- 记录操作结果到上下文消息，便于模型下一步决策

## 配置与文档
- 更新 `get_system_prompt` 的动作清单与参数说明
- 添加 `README_WINDOWS_ACTIONS.md`：使用示例、权限说明、依赖与回退策略

## 测试
- 每类动作添加一个简易脚本（如 `test_window_ops.py`、`test_clipboard_ops.py`、`test_screenshot.py`）
- 在 Windows 上逐项运行验证，保证默认与回退路径均能通过

## 实施步骤
1. 新增 `window.py`/`clipboard.py`/`screenshot.py` 等辅助模块（纯函数实现）
2. 在 `ActionHandler` 中注册新动作并调用辅助模块
3. 更新提示文档与可选依赖检测
4. 添加测试脚本并本地验证
5. 逐步开放到你的工作流（Trae）中使用

请确认以上方案；确认后我将直接实现并提供测试脚本与示例调用。