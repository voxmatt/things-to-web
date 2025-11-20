# Things 3 to Web

A Python tool that exports your [Things 3](https://culturedcode.com/things/) to-do lists to a beautiful, static website. Perfect for sharing your task lists publicly or creating a web-based view of your Things 3 data.

## Features

- 📋 **Extract todos from Things 3** using JavaScript for Automation (JXA)
- 🎨 **Beautiful, modern UI** with dark mode support
- ✅ **Shows task status** (completed/open) with visual indicators
- 📅 **Displays due dates** in a readable format
- 📝 **Includes task notes** for additional context
- 🌙 **Automatic dark mode** based on system preferences
- 📱 **Responsive design** that works on all devices

## Prerequisites

- **macOS** (required for Things 3 integration)
- **Things 3** app installed
- **Python 3.6+**

## Installation

1. Clone this repository:
```bash
git clone <repository-url>
cd "Things to Web"
```

2. No additional Python dependencies are required - the project uses only standard library modules!

## Usage

### Basic Usage

Extract todos from your "Today" list (default):

```bash
python main.py
```

### Specify a Different List

Extract todos from a specific Things 3 list:

```bash
python main.py --list "Work"
```

### Mock Mode

Test the application without accessing Things 3:

```bash
python main.py --mock
```

### Command-Line Options

- `--list <name>`: Specify the Things 3 list to export (default: "Today")
- `--repo <path>`: Path to local git repository for publishing (not yet implemented)
- `--mock`: Run with mock data for testing

## Project Structure

```
Things to Web/
├── main.py              # Main entry point and CLI
├── extractor.py         # Things 3 data extraction via JXA
├── generator.py         # Static site generation
├── templates/
│   └── index.html       # HTML template
├── static/
│   └── style.css        # Stylesheet with dark mode support
└── README.md            # This file
```

## How It Works

1. **Data Extraction** (`extractor.py`): Uses JavaScript for Automation (JXA) to communicate with Things 3 and retrieve todo items, including:
   - Task ID
   - Title
   - Notes
   - Status (open/completed)
   - Due date

2. **Site Generation** (`generator.py`): Takes the extracted data and generates a static HTML page using templates

3. **Template Rendering** (`templates/index.html`): A clean, modern template that displays your todos with proper formatting

4. **Styling** (`static/style.css`): Beautiful CSS with:
   - Inter font family for modern typography
   - Automatic dark/light mode switching
   - Smooth hover animations
   - Card-based layout with shadows

## Development

### Testing the Extractor

Run the extractor directly to see the raw JSON output:

```bash
python extractor.py
```

### Generating a Site

Currently, the site generation is implemented but not yet integrated into the main workflow. The `generator.py` module can be used to create static HTML from todo data.

## Customization

### Changing the Template

Edit `templates/index.html` to customize the HTML structure. The template uses these placeholders:
- `{{ todo_items }}`: Replaced with the generated todo list HTML
- `{{ last_updated }}`: Replaced with the current timestamp

### Styling

Modify `static/style.css` to change colors, fonts, or layout. The CSS uses CSS custom properties (variables) for easy theming:

```css
:root {
    --bg-color: #f5f5f7;
    --card-bg: #ffffff;
    --text-primary: #1d1d1f;
    --text-secondary: #86868b;
    --accent-color: #007aff;
}
```

## Roadmap

- [ ] Complete git repository integration for automatic publishing
- [ ] Add support for multiple lists on one page
- [ ] Implement automatic refresh/sync
- [ ] Add filtering and sorting options
- [ ] Support for tags and projects
- [ ] Export to other formats (JSON, Markdown)

## Troubleshooting

### "List not found" error

Make sure the list name exactly matches the name in Things 3. List names are case-sensitive.

### Permission errors

The first time you run the script, macOS may ask for permission to control Things 3. Grant this permission in System Preferences > Security & Privacy > Privacy > Automation.

### osascript errors

Ensure Things 3 is installed and you have the necessary permissions to run AppleScript/JXA commands.

## License

This project is open source and available under the MIT License.

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## Acknowledgments

- Built for [Things 3](https://culturedcode.com/things/) by Cultured Code
- Uses [Inter font](https://rsms.me/inter/) by Rasmus Andersson
