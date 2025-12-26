# Filesystem Skill

This skill provides tools for file and directory management.

## Capabilities

- **Navigation**: `OpenFileExplorer`
- **Reading**: `OpenFile` (opens in default app), `ReadFile` (internal content reading)
- **Writing**: `CreateFile` (write content to file)
- **Management**: `CopyFile`, `MoveFile`, `DeleteFile`
- **Search**: `SearchFile`

## Usage Examples

### Search for a PDF
```json
{
  "_metadata": "do",
  "action": "SearchFile",
  "file_name": "*.pdf",
  "search_path": "C:\\Users\\User\\Documents"
}
```

### Create a Log File
```json
{
  "_metadata": "do",
  "action": "CreateFile",
  "file_path": "C:\\Temp\\log.txt",
  "content": "Log entry 1"
}
```
