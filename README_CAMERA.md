# 摄像头与拍照功能

- 新增动作：`OpenCamera`、`AnalyzeMood`、`CapturePhoto`
- 依赖：`opencv-python`

## 安装

```
pip install -r pc_agent/requirements.txt
```

## 用法示例

- 打开摄像头应用
```
{"_metadata":"do","action":"OpenCamera"}
```

- 拍照并保存到图片目录
```
{"_metadata":"do","action":"CapturePhoto","save_path":"C:\\Users\\Me\\Pictures\\photo.jpg","format":"jpg","device_index":0}
```

- 基础情绪检测
```
{"_metadata":"do","action":"AnalyzeMood"}
```

## 快速脚本

- `python pc_agent/capture_photo.py`：拍照后保存到图片目录或桌面
- `python pc_agent/analyze_mood.py`：打开摄像头并输出情绪结果

## 说明

- `OpenCamera` 优先调用系统摄像头应用；无法调用时回退到 OpenCV 预览
- `CapturePhoto` 使用 OpenCV 直接抓取一帧并保存
- `device_index` 为摄像头索引，通常为 `0`

