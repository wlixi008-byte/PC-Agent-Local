# Browser Skill

This skill provides web browsing capabilities.

## Capabilities

- **Launch**: `OpenBrowser` (supports default, chrome, edge, firefox)
- **Navigation**: `OpenURL`
- **Search**: `SearchBrowser` (supports google, bing, baidu)

## Usage Examples

### Search Google
```json
{
  "_metadata": "do",
  "action": "SearchBrowser",
  "query": "Anthropic Computer Use",
  "browser": "chrome"
}
```

### Open a Specific Page
```json
{
  "_metadata": "do",
  "action": "OpenURL",
  "url": "https://www.python.org"
}
```
