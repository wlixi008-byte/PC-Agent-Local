# Computer Control Skill

This skill provides comprehensive control over the computer's mouse, keyboard, and screen.
It is based on the Anthropic Computer Use tool definition but adapted for Windows via pywin32.

## Actions

The agent can perform various actions using the `computer` tool (which maps to specific internal actions in this agent).
However, for this Skill definition, we expose the high-level capabilities that map to our existing ActionHandler actions.

### Available Commands

1.  **Mouse Control**
    *   `MoveResizeWindow`: Move or resize windows.
    *   `ActivateWindow`: Focus a window.
    *   `Click`: (Implemented via `LaunchApp` or specific script in future, currently use `ActivateWindow` + `TypeText` for interaction)

2.  **Keyboard Control**
    *   `TypeText`: Type text into the active window.
    *   `TypeInWindow`: Type text into a specific window.
    *   `SendKeys`: (Internal) Send raw key combinations.

3.  **Screen Interaction**
    *   `CaptureScreenshot`: Take a full screen screenshot.
    *   `CaptureActiveWindow`: Capture the active window.
    *   `CaptureRegion`: Capture a specific screen region.

4.  **Application Management**
    *   `LaunchApp`: Start an application.
    *   `CloseApp`: Close an application.
    *   `ListWindows`: See what's open.

## Usage Examples

### Typing in Notepad
```json
{
  "_metadata": "do",
  "action": "LaunchApp",
  "app": "notepad"
}
```
Wait for it to open...
```json
{
  "_metadata": "do",
  "action": "TypeText",
  "text": "Hello from the Computer Skill!"
}
```

### Taking a Screenshot
```json
{
  "_metadata": "do",
  "action": "CaptureScreenshot",
  "save_path": "C:\\Users\\User\\Desktop\\screen.png"
}
```

### managing Windows
```json
{
  "_metadata": "do",
  "action": "ListWindows"
}
```
Then pick a window to activate:
```json
{
  "_metadata": "do",
  "action": "ActivateWindow",
  "window_title": "Untitled - Notepad"
}
```
