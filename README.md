# Personal Website

A modern personal website built with Python Flask.

## Features

- 🎨 Beautiful, responsive design
- 📱 Mobile-friendly interface
- 🚀 Fast and lightweight
- 🔧 Easy to customize

## Prerequisites

- Python 3.9 or higher
- [UV](https://github.com/astral-sh/uv) - Fast Python package installer

## Installation

### 1. Install UV (if not already installed)

```bash
# On macOS/Linux
curl -LsSf https://astral.sh/uv/install.sh | sh

# Or using Homebrew
brew install uv

# Or using pip
pip install uv
```

### 2. Set up the project

```bash
# Install dependencies using UV
uv sync

# This will create a virtual environment and install all dependencies
```

## Running the Application

### Option 1: Using UV directly

```bash
# Run the Flask app
uv run flask --app app run

# Or with debug mode and custom host/port
uv run python app.py
```

### Option 2: Activate the virtual environment

```bash
# Activate the virtual environment created by UV
source .venv/bin/activate  # On macOS/Linux
# or
.venv\Scripts\activate  # On Windows

# Then run Flask
python app.py
```

The application will be available at `http://localhost:5000`

## Project Structure

```
qqss_web-/
├── app.py                 # Main Flask application
├── pyproject.toml         # Project dependencies (UV)
├── templates/             # HTML templates
│   ├── base.html
│   ├── index.html
│   ├── about.html
│   ├── projects.html
│   └── contact.html
├── static/                # Static files
│   ├── css/
│   │   └── style.css
│   └── js/
│       └── main.js
└── README.md
```

## Pages

- **Home** (`/`) - Landing page with hero section and features
- **About** (`/about`) - About me page with skills and experience
- **Projects** (`/projects`) - Portfolio of projects
- **Contact** (`/contact`) - Contact form and information

## Customization

1. **Update content**: Edit the HTML templates in `templates/`
2. **Change styling**: Modify `static/css/style.css`
3. **Add functionality**: Update `app.py` with new routes
4. **Update contact info**: Edit `templates/contact.html`

## Development

### Adding new dependencies

```bash
# Add a new package
uv add package-name

# Add a development dependency
uv add --dev package-name
```

### Updating dependencies

```bash
# Update all dependencies
uv sync --upgrade
```

## License

This project is open source and available for personal use.
