# Contributing to Fake Job Detector

First off, thank you for considering contributing to Fake Job Detector! 🎉

It's people like you that make this tool a powerful protection for job seekers worldwide.

## 🌟 How Can I Contribute?

### Reporting Bugs

Before creating bug reports, please check the existing issues to avoid duplicates. When creating a bug report, include:

- **Clear title and description**
- **Steps to reproduce** the behavior
- **Expected vs actual behavior**
- **Screenshots** if applicable
- **Environment details** (OS, Chrome version, Python version)

### Suggesting Enhancements

Enhancement suggestions are tracked as GitHub issues. When creating an enhancement suggestion, include:

- **Clear use case** - Why is this enhancement needed?
- **Proposed solution** - How should it work?
- **Alternatives considered** - What other approaches did you consider?

### Pull Requests

1. **Fork** the repo and create your branch from `main`
2. **Make your changes** following our coding standards
3. **Test your changes** thoroughly
4. **Update documentation** if needed
5. **Write clear commit messages**
6. **Submit a pull request**

## 🎯 Good First Issues

Look for issues labeled `good-first-issue` - these are great entry points!

### Example Good First Issues:
- Add support for a new job site
- Improve error messages
- Add unit tests
- Enhance documentation
- UI/UX improvements

## 💻 Development Setup

### Prerequisites
```bash
# Python 3.11+
python --version

# Chrome Browser
chrome --version
```

### Setup Steps

1. **Clone your fork**
```bash
git clone https://github.com/YOUR_USERNAME/fake-job-detector.git
cd fake-job-detector
```

2. **Install dependencies**
```bash
# ML dependencies
cd ml
pip install -r requirements.txt

# Backend dependencies
cd ../backend
pip install -r requirements.txt
```

3. **Train the model** (first time only)
```bash
cd ../ml
python train_model.py
```

4. **Run the backend**
```bash
cd ../backend
uvicorn main:app --reload
```

5. **Load extension in Chrome**
- Navigate to `chrome://extensions/`
- Enable "Developer mode"
- Click "Load unpacked"
- Select the `extension/` folder

## 📝 Coding Standards

### Python Code Style

- Follow **PEP 8**
- Use **type hints** where applicable
- Write **docstrings** for all functions
- Keep functions **small and focused**
- Use **meaningful variable names**

**Example:**
```python
def clean_text(text: str) -> str:
    """
    Clean and normalize text data.
    
    Args:
        text: Raw input text
        
    Returns:
        Cleaned and normalized text
    """
    # Implementation
    pass
```

### JavaScript Code Style

- Use **ES6+** features
- Follow **Airbnb JavaScript Style Guide**
- Use **const/let** instead of var
- Write **clear comments** for complex logic

**Example:**
```javascript
/**
 * Extract job posting text from the page
 * @returns {string|null} Extracted text or null if not found
 */
function extractJobText() {
  // Implementation
}
```

### Commit Messages

Write clear, descriptive commit messages:

```
Add support for Monster.com job listings

- Update site selectors configuration
- Add Monster-specific text extraction
- Update documentation
```

## 🧪 Testing

### Manual Testing Checklist

Before submitting a PR, verify:

- [ ] Backend API responds correctly
- [ ] Extension loads without errors
- [ ] Job postings are correctly analyzed
- [ ] UI displays risk levels properly
- [ ] No console errors

### Automated Tests

```bash
# Run backend tests (when available)
cd backend
pytest

# Run ML pipeline test
cd ../ml
python train_model.py --test-mode
```

## 📚 Documentation

When adding features, update:
- `README.md` - If user-facing changes
- `docs/API.md` - If API changes
- `docs/EXTENSION_GUIDE.md` - If extension changes
- Code comments - Always!

## 🎨 Design Guidelines

### UI/UX Principles

- **User-first** - Prioritize clarity over complexity
- **Accessible** - Follow WCAG 2.1 AA standards
- **Consistent** - Use existing color schemes and spacing
- **Responsive** - Work on all screen sizes

### Color Palette

- **Primary**: Purple gradient (#667eea to #764ba2)
- **Success/Low Risk**: Green (#10b981)
- **Warning/Medium Risk**: Orange (#f59e0b)
- **Danger/High Risk**: Red (#ef4444)
- **Neutral**: Gray scale (#6b7280, #111827)

## 🏷️ Issue Labels

- `bug` - Something isn't working
- `enhancement` - New feature or request
- `good-first-issue` - Good for newcomers
- `help-wanted` - Extra attention needed
- `documentation` - Improvements to docs
- `ui/ux` - User interface improvements

## 🚀 Release Process

1. Version bump in relevant files
2. Update CHANGELOG.md
3. Create release branch
4. Test thoroughly
5. Merge to main
6. Tag release
7. Publish Chrome extension
8. Announce in Discussions

## ❓ Questions?

- **General questions**: [GitHub Discussions](https://github.com/yourusername/fake-job-detector/discussions)
- **Bug reports**: [GitHub Issues](https://github.com/yourusername/fake-job-detector/issues)
- **Security issues**: Email maintainers privately

## 🤝 Code of Conduct

This project follows the [Contributor Covenant](https://www.contributor-covenant.org/) Code of Conduct. By participating, you agree to uphold this code.

### Our Standards

- **Be respectful** and inclusive
- **Be collaborative** and constructive
- **Focus on what's best** for the community
- **Show empathy** towards others

---

## 🎓 Learning Resources

New to contributing? Check out:
- [First Contributions](https://github.com/firstcontributions/first-contributions)
- [How to Contribute to Open Source](https://opensource.guide/how-to-contribute/)
- [GitHub Flow](https://guides.github.com/introduction/flow/)

---

**Thank you for making Fake Job Detector better! 🙏**
