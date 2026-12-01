# Screens

Wireframes, mockups, and clickable pages for the box live here, one folder per screen.

## How to add one

1. Make a folder named for the screen, for example `qr-landing`.
2. Put your files in it. For a clickable page, use a single `index.html` with no outside dependencies and no tracking.
3. Add a `README.md` based on the [screen brief template](../templates/screen-brief.md).
4. Open a pull request, or post the files on an issue and a maintainer will add them.

Nothing here is the chosen design. Every screen is an idea to react to, and every screen must work with no login.
## Bin Labels with Icons

Each bin in Swapatron5000 is labeled with a unique icon to indicate its purpose and contents. Here's a breakdown of the icon system:

### Icon Legend
- **📦** - General storage bin (default)
- **🔋** - Battery/Power-related items
- **🔌** - Electronics/components
- **🛠️** - Tools/equipment
- **📦📦** - Bulk items (multiple units)
- **⚠️** - Hazardous materials (requires special handling)
- **📦+** - Items needing assembly

### Label Format
Labels follow this format:  
`[ICON] [BIN NUMBER] - [DESCRIPTION]`  
Example: `🔋 B12 - LiPo Battery Pack (12V 5000mAh)`

Icons are implemented using Unicode emojis for consistency across platforms. The color scheme matches the bin's physical label for quick visual identification.
