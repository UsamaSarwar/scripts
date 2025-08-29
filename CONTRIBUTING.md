# Contributing to Python Scripts Collection

Thank you for your interest in contributing to this collection of Python scripts! We welcome
contributions from developers of all skill levels.

> **💖 Before you start:** If you find this project helpful, consider
> [buying me a coffee](https://buymeacoffee.com/usamasarwar) to support ongoing development! ☕

## 🎯 How to Contribute

### 1. Types of Contributions

We welcome several types of contributions:

- **New Scripts**: Add your own useful Python scripts
- **Bug Fixes**: Fix issues in existing scripts
- **Documentation**: Improve README files and documentation
- **Enhancements**: Improve existing scripts with new features
- **Testing**: Add tests for existing scripts

### 2. Getting Started

1. **Fork the repository** on GitHub
2. **Clone your fork** locally:
   ```bash
   git clone https://github.com/your-username/scripts.git
   cd scripts
   ```
3. **Set up the development environment**:
   ```bash
   cd scripts
   python3 setup_requirements.py
   ```

### 3. Adding a New Script

When adding a new script, please place it in the `scripts/` folder and follow this structure:

```
scripts/your-script-name/
├── README.md                    # Detailed documentation
├── your_script.py              # Main Python script
└── [optional-files]            # Any additional files needed
```

#### Script Guidelines

- **Use descriptive names**: Choose clear, descriptive names for your scripts and folders
- **Follow PEP 8**: Ensure your Python code follows PEP 8 style guidelines
- **Add docstrings**: Include docstrings for functions and classes
- **Handle errors gracefully**: Implement proper error handling
- **Be respectful**: Ensure your scripts are respectful of external services and APIs

#### Documentation Requirements

Each script must include a `README.md` with:

- **Clear description** of what the script does
- **Installation instructions**
- **Usage examples**
- **Configuration options**
- **Requirements and dependencies**
- **Disclaimer/warnings** if applicable

### 4. Submission Process

1. **Create a feature branch**:

   ```bash
   git checkout -b feature/your-script-name
   ```

2. **Make your changes**:

   - Add your script in a new folder
   - Include comprehensive documentation
   - Update the main README.md script table
   - Add any new dependencies to `scripts/setup_requirements.py`

3. **Test thoroughly**:

   - Test your script with different inputs
   - Ensure it doesn't break existing functionality
   - Verify all documentation is accurate

4. **Commit your changes**:

   ```bash
   git add .
   git commit -m "Add: [script-name] - Brief description"
   ```

5. **Push to your fork**:

   ```bash
   git push origin feature/your-script-name
   ```

6. **Create a Pull Request**:
   - Go to the original repository on GitHub
   - Click "New Pull Request"
   - Provide a clear description of your changes

## 📋 Code Standards

### Python Code Style

- Follow [PEP 8](https://www.python.org/dev/peps/pep-0008/)
- Use meaningful variable and function names
- Include type hints where appropriate
- Add docstrings for all functions and classes

### Example Code Structure

```python
#!/usr/bin/env python3
"""
Script Name: Brief description
Author: Your Name
Description: Longer description of what the script does
"""

import os
import sys
from typing import Optional

def main_function(param: str) -> Optional[str]:
    """
    Brief description of the function.

    Args:
        param (str): Description of the parameter

    Returns:
        Optional[str]: Description of return value
    """
    # Your code here
    pass

if __name__ == "__main__":
    main_function()
```

### Commit Message Format

- Use clear, descriptive commit messages
- Start with a verb (Add, Fix, Update, Remove)
- Include the script name in brackets
- Examples:
  - `Add: [web-scraper] - New script for scraping product prices`
  - `Fix: [komarev-view-counter] - Handle connection timeout errors`
  - `Update: [README] - Add installation instructions`

## 🚫 What Not to Include

- **Malicious code**: No scripts designed to harm systems or services
- **Copyrighted content**: Don't include copyrighted code without permission
- **Sensitive data**: Never include API keys, passwords, or personal information
- **Spam scripts**: No scripts designed to spam or abuse services
- **Poorly documented code**: All scripts must be well-documented

## 🔍 Review Process

All contributions go through a review process:

1. **Automated checks**: Code style and basic functionality
2. **Manual review**: Code quality, documentation, and safety
3. **Testing**: Ensuring the script works as described
4. **Feedback**: You may receive feedback for improvements

## 📞 Getting Help

If you need help with your contribution:

- **Open an issue** for questions about the contribution process
- **Start a discussion** for general questions
- **Check existing issues** to see if your question has been answered

## 🎉 Recognition

Contributors will be recognized in:

- The main README.md file
- Individual script documentation (if applicable)
- Release notes for significant contributions

## 📄 License

By contributing to this project, you agree that your contributions will be licensed under the same
license as the project (MIT License).

---

Thank you for helping make this collection of scripts better for everyone! 🚀
