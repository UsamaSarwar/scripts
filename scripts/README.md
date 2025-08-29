# Scripts Directory

This directory contains all the Python scripts in this collection. Each script is organized in its
own folder with comprehensive documentation.

## 📋 Available Scripts

| Script                                           | Description                                                  | Status      |
| ------------------------------------------------ | ------------------------------------------------------------ | ----------- |
| [setup_requirements.py](./setup_requirements.py) | One-time setup script to install all dependencies            | 🔧 Setup    |
| [komarev-view-counter](./komarev-view-counter/)  | GitHub profile view counter automation using Komarev service | ✅ Active   |
| [tiktok-views](./tiktok-views/)                  | TikTok views vulnerability checker for security research     | 🔍 Research |

## 🚀 Getting Started

1. **Install dependencies** (one time setup):

   ```bash
   python3 setup_requirements.py
   ```

2. **Navigate to any script folder** and run it directly:

   ```bash
   cd script-name/
   python3 script_name.py
   ```

   # Follow the script's specific README

   ```

   ```

## 📁 Script Structure

Each script folder should follow this structure:

```
script-name/
├── README.md                    # Detailed documentation
├── script_name.py              # Main Python script
└── [optional-files]            # Any additional files needed
```

## 🤝 Adding New Scripts

When adding a new script to this directory:

1. Create a new folder with a descriptive kebab-case name
2. Include a comprehensive README.md
3. Follow the existing naming conventions
4. Add any new dependencies to `setup_requirements.py`
5. Update the table above
6. Test thoroughly before submitting

For detailed contribution guidelines, see [../CONTRIBUTING.md](../CONTRIBUTING.md).

## 🛠️ VS Code Setup & Troubleshooting

### Setting up VS Code for these Scripts

1. **Install Extensions**:

   - Python (by Microsoft)
   - Code Runner (by Jun Han) - for "Run Code" button

2. **Configure Python Interpreter**:
   - Press `Cmd+Shift+P` (macOS) or `Ctrl+Shift+P` (Windows/Linux)
   - Type "Python: Select Interpreter"
   - Choose `/opt/homebrew/bin/python3` (or your system Python path)

### Common Issues

**Issue**: "Import 'requests' could not be resolved from source"

- **Solution**: Make sure VS Code is using the correct Python interpreter
- **Check**: The workspace settings in `.vscode/settings.json` should point to your system Python
- **Verify**: Run `python3 -c "import requests; print('OK')"` in terminal to confirm requests is
  installed

**Issue**: "Run Code" button doesn't work

- **Solution**: Install the Code Runner extension
- **Alternative**: Use `F5` to run with the Python debugger

### Manual Configuration

If automatic setup doesn't work, create/edit `.vscode/settings.json`:

```json
{
	"python.defaultInterpreterPath": "/opt/homebrew/bin/python3",
	"code-runner.executorMap": {
		"python": "cd $dir && python3 $fileName"
	}
}
```
