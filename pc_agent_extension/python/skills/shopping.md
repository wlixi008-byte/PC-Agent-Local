# Shopping Skill

This skill provides a standardized workflow for product research and shopping assistance.
It automates the process of finding recommendations, checking prices, and watching reviews.

## Capabilities

- **Product Research**: `Shopping_Search`
  - Automatically opens browser tabs for:
    1. Latest recommendations and cost-performance analysis
    2. Real-time price checks for popular models
    3. Video reviews and "avoiding pitfalls" guides

## Usage Examples

### Basic Product Search
When you want to buy something specific within a budget.

```bash
# Syntax: python universal_search.py "product_name" "budget"
python universal_search.py "mechanical keyboard" "200 yuan"
```

### Complex Search
For more specific requirements, include them in the product name.

```bash
python universal_search.py "wireless gaming mouse" "under 500"
```

## Internal Implementation
The skill uses the `universal_search.py` script located in the `pc_agent` directory.
It leverages the `Browser` skill to perform multiple targeted searches simultaneously.
