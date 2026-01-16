# 🚀 GitHub Issues & Contribution Strategy

**Purpose**: Make this repository welcoming and contribution-ready for developers worldwide, with special focus on Indian job seekers and contributors.

---

## Repository Label Strategy

### Core Labels (Apply These to Issues)

| Label | Color | Purpose | When to Use |
|-------|-------|---------|-------------|
| `good first issue` | Green `#7057ff` | Beginner-friendly tasks | Issues suitable for first-time contributors |
| `help wanted` | Yellow `#fbca04` | Community help needed | Complex issues where we need assistance |
| `bug` | Red `#d73a4a` | Something isn't working | Broken functionality or errors |
| `enhancement` | Blue `#a2eeef` | New feature or improvement | Feature requests or improvements |
| `documentation` | Light blue `#0075ca` | Docs need updating | README, guides, or code comments |
| `india-specific` | Orange `#ff9933` | India-focused features | Naukri, Internshala, Indian job portals |
| `beginner` | Light green `#c2e0c6` | No prior experience needed | Tasks requiring minimal background |
| `testing` | Purple `#d876e3` | QA and testing tasks | Manual testing, edge cases |
| `design` | Pink `#e99695` | UI/UX improvements | Visual design, user experience |

### How to Apply Labels in GitHub

```
1. Go to repository Settings → Labels
2. Create each label with specified color
3. When creating issues, select appropriate labels
4. Aim for 2-3 labels per issue (e.g., "good first issue" + "documentation")
```

---

## Ready-to-Create GitHub Issues

Copy-paste these directly into GitHub Issues tab.

---

## 🇮🇳 Issue #1: Add Support for Naukri.com

**Labels**: `good first issue`, `enhancement`, `india-specific`, `beginner`

### 📝 Description

Naukri.com is India's #1 job portal with millions of active users. Currently, our extension only works on LinkedIn, Indeed, and Glassdoor. We should add Naukri support to protect Indian job seekers.

### 🎯 Goal

Enable the Chrome extension to automatically detect and analyze job postings on Naukri.com.

### 📚 What You'll Work On

**Files to modify**:
1. `extension/manifest.json` - Add Naukri.com permissions
2. `extension/content.js` - Add Naukri selectors to `SITE_SELECTORS` object

### ✅ Acceptance Criteria

- [ ] Extension activates on `*.naukri.com/*` URLs
- [ ] Job title is extracted correctly
- [ ] Job description is extracted correctly  
- [ ] Badge appears and shows risk assessment
- [ ] No console errors
- [ ] Tested on at least 3 different Naukri job postings

### 💡 Step-by-Step Guide

1. **Visit Naukri.com**:
   - Go to https://www.naukri.com/
   - Click on any job posting

2. **Find CSS Selectors**:
   - Right-click on job title → Inspect
   - Note the CSS class or ID (e.g., `.job-title`)
   - Right-click on job description → Inspect
   - Note the CSS selector (e.g., `.job-desc`)

3. **Test in Console**:
   ```javascript
   document.querySelector('.your-selector')
   // Should return the element
   ```

4. **Update Code**:
   ```javascript
   // In extension/content.js, add to SITE_SELECTORS:
   'naukri.com': {
     title: '.job-title-selector',
     description: '.job-description-selector',
     container: '.job-container-selector'
   }
   ```

5. **Update Manifest**:
   ```json
   // In extension/manifest.json, add to host_permissions:
   "https://*.naukri.com/*"
   ```

### 🛠️ Skills Required

- Basic JavaScript (reading objects/arrays)
- Basic HTML/CSS (understanding selectors)
- Chrome DevTools (inspect element)

**No prior extension development experience needed!**

### 🎓 What You'll Learn

- How Chrome extensions work
- CSS selector syntax
- Working with the DOM
- Open-source contribution workflow

### ❓ Questions?

Comment on this issue or ask in [Discussions](https://github.com/yourusername/fake-job-detector/discussions). We're here to help!

---

## 🇮🇳 Issue #2: Add Support for Internshala

**Labels**: `good first issue`, `enhancement`, `india-specific`, `beginner`

### 📝 Description

Internshala is the go-to platform for students and freshers in India looking for internships and entry-level jobs. Many scam postings target inexperienced candidates. Let's protect them!

### 🎯 Goal

Enable automatic fraud detection on Internshala.com job and internship postings.

### 📚 What You'll Work On

Same as Issue #1, but for Internshala:
- `extension/manifest.json` - Add permissions
- `extension/content.js` - Add selectors

### ✅ Acceptance Criteria

- [ ] Works on `*.internshala.com/*` URLs
- [ ] Extracts internship/job title and description
- [ ] Badge appears correctly
- [ ] Tested on both internship and job postings

### 💡 Helpful Hints

Internshala has two types of postings:
1. **Internships** (most common)
2. **Jobs** (newer feature)

Make sure your selectors work for both!

**Example URL**: https://internshala.com/internships/

### 🛠️ Skills Required

- Basic JavaScript
- CSS selectors
- Chrome DevTools

**Perfect for first-time contributors!**

---

## 🇮🇳 Issue #3: Identify India-Specific Scam Patterns

**Labels**: `enhancement`, `india-specific`, `help wanted`, `documentation`

### 📝 Description

Job scams in India often have unique patterns not found in Western markets. For example:
- "Bond agreements" requiring upfront payment
- Fake "training fees" or "certification fees"
- Scams targeting students with "100% placement" claims

We should document these patterns to improve our model.

### 🎯 Goal

Create a document listing India-specific job scam red flags.

### 📚 What You'll Create

**New file**: `docs/SCAM_PATTERNS_INDIA.md`

**Content should include**:
- Common scam phrases in Indian context
- Legitimate vs fake "work from home" indicators
- Regional language variations (if applicable)
- Examples of real scams (anonymized)

### ✅ Acceptance Criteria

- [ ] Document lists at least 10 India-specific red flags
- [ ] Each red flag has explanation
- [ ] Examples provided (anonymized)
- [ ] Written in simple English
- [ ] Linked from main README

### 💡 Research Sources

- Personal experience (if you've seen scams)
- Indian job forums (Quora, Reddit r/india)
- News articles about job scams in India
- Government consumer protection sites

### 🛠️ Skills Required

- Research skills
- Good writing (clear, concise)
- Understanding of Indian job market

**No coding required!** This is a documentation task.

### 🎓 What You'll Learn

- Open-source documentation practices
- Research and citation
- How to structure technical writing

---

## Issue #4: Improve Error Messages in Backend

**Labels**: `good first issue`, `enhancement`, `documentation`

### 📝 Description

When the model files are missing, users see a generic Python error. We can make this more helpful!

### Current Behavior

```
FileNotFoundError: [Errno 2] No such file or directory: '../models/model.pkl'
```

### Desired Behavior

```
❌ Model files not found!

Please train the model first:
  cd ml
  pip install -r requirements.txt
  python train_model.py

This will create the required files in models/ directory.
```

### 📚 What You'll Work On

**File**: `backend/predictor.py` (lines 30-50)

### ✅ Acceptance Criteria

- [ ] Error message is user-friendly
- [ ] Provides step-by-step fix instructions
- [ ] Works when model files are missing
- [ ] Works when only some files are missing
- [ ] No technical jargon

### 💡 Implementation Hint

```python
# Wrap file loading in try-except
try:
    with open(model_path / 'model.pkl', 'rb') as f:
        self.model = pickle.load(f)
except FileNotFoundError:
    print("❌ Model files not found!")
    print("\nPlease train the model first:")
    print("  cd ml")
    print("  python train_model.py")
    sys.exit(1)
```

### 🛠️ Skills Required

- Basic Python
- Exception handling
- File I/O

---

## Issue #5: Add Unit Tests for Text Preprocessing

**Labels**: `good first issue`, `testing`, `help wanted`

### 📝 Description

The `clean_text()` function is critical - it must work identically during training and prediction. Let's add tests to ensure it never breaks!

### 🎯 Goal

Create comprehensive unit tests for text preprocessing.

### 📚 What You'll Create

**New file**: `backend/tests/test_predictor.py`

**Test cases to implement**:
```python
def test_clean_text_lowercase():
    # "HELLO" should become "hello"
    
def test_clean_text_removes_urls():
    # "Visit http://example.com" should remove URL
    
def test_clean_text_removes_emails():
    # "contact test@test.com" should remove email
    
def test_clean_text_removes_stopwords():
    # "the quick brown fox" should remove "the"
    
def test_clean_text_handles_empty():
    # "" should return ""
```

### ✅ Acceptance Criteria

- [ ] At least 5 test cases written
- [ ] All tests pass
- [ ] Tests use pytest framework
- [ ] Tests are readable and well-commented
- [ ] Coverage includes edge cases

### 💡 Getting Started with pytest

```bash
# Install pytest
pip install pytest

# Create test file
# tests/test_predictor.py

# Run tests
pytest tests/
```

### 🛠️ Skills Required

- Python basics
- pytest framework (we'll help you learn!)

### 🎓 What You'll Learn

- Unit testing
- Test-Driven Development (TDD)
- pytest framework
- Code quality practices

---

## Issue #6: Create Demo GIF for README

**Labels**: `good first issue`, `documentation`, `design`

### 📝 Description

A picture is worth a thousand words, but a GIF is worth a million! Let's create an animated demo showing the extension in action.

### 🎯 Goal

Record a 30-second GIF showing the complete user flow.

### 📚 What to Capture

**Flow** (30-45 seconds):
1. Chrome browser with extension installed
2. Navigate to LinkedIn jobs
3. Click on a job posting
4. Show badge appearing (highlight it)
5. Click badge to expand details
6. Show risk level and keywords
7. Click extension icon to show popup

### ✅ Acceptance Criteria

- [ ] GIF is clear and easy to follow
- [ ] Resolution: 1280px width minimum
- [ ] File size: Under 5MB
- [ ] Shows complete workflow
- [ ] No personal information visible
- [ ] Saved as `docs/assets/demo_workflow.gif`
- [ ] README updated with embedded GIF

### 💡 Recommended Tools

**Free Recording Tools**:
- **LICEcap** (Windows/Mac) - Lightweight, easy to use
- **ScreenToGif** (Windows) - More features, customizable
- **Kap** (Mac) - Beautiful, modern interface

**Optimization**:
- Use ezgif.com to reduce file size
- Target 15 fps (smooth but small file)
- Crop to relevant area only

### 🛠️ Skills Required

- Screen recording software
- Basic video editing
- GIF optimization

**No coding required!**

### 🎓 What You'll Learn

- Creating demos for documentation
- GIF optimization techniques
- Visual communication

---

## Issue #7: Add Keyboard Shortcuts

**Labels**: `enhancement`, `help wanted`

### 📝 Description

Power users love keyboard shortcuts! Let's add hotkeys for common actions.

### 🎯 Goal

Implement Chrome extension keyboard shortcuts.

### 📚 Proposed Shortcuts

- `Alt+F` - Toggle badge visibility
- `Alt+R` - Re-analyze current page
- `Alt+D` - Open extension popup

### 📖 Reference

Chrome Commands API: https://developer.chrome.com/docs/extensions/reference/commands/

### ✅ Acceptance Criteria

- [ ] Shortcuts work on all job sites
- [ ] Shortcuts listed in extension description
- [ ] No conflicts with browser defaults
- [ ] Works on Windows, Mac, Linux

### 🛠️ Skills Required

- JavaScript (Intermediate)
- Chrome Extension APIs
- Event handling

---

## Issue #8: Dark Mode for Extension Popup

**Labels**: `good first issue`, `design`, `enhancement`

### 📝 Description

The popup currently has a light theme. Let's add dark mode that respects system preferences!

### 🎯 Goal

Implement automatic dark mode based on user's system theme.

### 📚 What You'll Work On

**File**: `extension/popup.css`

### ✅ Acceptance Criteria

- [ ] Dark mode activates when system is in dark mode
- [ ] All text is readable (proper contrast)
- [ ] Colors maintain risk-level meanings (🟢🟡🔴)
- [ ] Smooth transition between themes
- [ ] No flickering on load

### 💡 Implementation

```css
@media (prefers-color-scheme: dark) {
  body {
    background: #1f2937;
    color: #f3f4f6;
  }
  
  .risk-badge {
    background: #374151;
  }
  
  /* Add more dark mode styles */
}
```

### 🛠️ Skills Required

- CSS (Basic to intermediate)
- Color theory (contrast, accessibility)

---

## 🚀 Contributor Onboarding Flow

### For First-Time Contributors

**Welcome!** Here's how to get started:

#### Step 1: Find an Issue

Look for issues with these labels:
- 🟢 `good first issue` - Perfect for beginners
- 🔰 `beginner` - No prior experience needed
- 📝 `documentation` - No coding required

**Recommended first issues**:
1. Issue #1 (Naukri.com) - If you're from India
2. Issue #6 (Demo GIF) - If you prefer visual work
3. Issue #4 (Error messages) - If you want to code

#### Step 2: Claim the Issue

Comment on the issue: **"I'd like to work on this!"**

We'll respond within 24 hours and assign it to you.

#### Step 3: Set Up Your Environment

```bash
# Fork the repo on GitHub
# Clone your fork
git clone https://github.com/YOUR_USERNAME/fake-job-detector.git
cd fake-job-detector

# Create a new branch
git checkout -b fix-issue-X

# Follow setup in README.md
```

#### Step 4: Make Your Changes

- Read the issue description carefully
- Check the acceptance criteria
- Ask questions if stuck (comment on issue)
- Test your changes locally

#### Step 5: Submit a Pull Request

```bash
# Commit your changes
git add .
git commit -m "Add Naukri.com support (fixes #1)"

# Push to your fork
git push origin fix-issue-X

# Open PR on GitHub
# Link to the issue in PR description: "Fixes #1"
```

#### Step 6: Code Review

- Maintainers will review within 48 hours
- We may suggest changes (it's normal!)
- Make requested changes if needed
- Once approved, we'll merge!

**You're now an open-source contributor! 🎉**

---

### Where to Ask Questions

**Before you start**:
- Read the issue description
- Check [`CONTRIBUTING.md`](../CONTRIBUTING.md)
- Check [`docs/QUICK_START.md`](QUICK_START.md)

**Still stuck?**
- Comment on the issue
- Start a [Discussion](https://github.com/yourusername/fake-job-detector/discussions)
- Tag a maintainer with @username

**We're friendly! No question is too basic.** 😊

---

## 👨‍💼 Maintainer Guidelines

### Reviewing Pull Requests

**Quick Checklist**:
- [ ] PR links to an issue (`Fixes #X`)
- [ ] Changes match issue requirements
- [ ] Code is clean and commented
- [ ] No hardcoded values (use env vars)
- [ ] Tests pass (if applicable)
- [ ] Documentation updated (if applicable)

### Quality Expectations

**Code**:
- ✅ Readable variable names
- ✅ Comments explain WHY, not WHAT
- ✅ Follows existing code style
- ✅ No console.log() in production code

**Documentation**:
- ✅ Clear and concise
- ✅ Beginner-friendly language
- ✅ Examples provided
- ✅ No typos

**Commits**:
- ✅ Descriptive commit messages
- ✅ One logical change per commit
- ✅ No merge commits (rebase preferred)

### Merge Criteria

**Merge when**:
- All checklist items pass
- No merge conflicts
- At least 1 maintainer approval
- CI checks pass (when set up)

**Don't merge if**:
- Tests fail
- Large scope creep (suggest splitting)
- No issue linked
- Breaking changes without discussion

### Providing Feedback

**Do**:
- ✅ Be specific: "Line 23: consider using..." not "needs work"
- ✅ Be encouraging: "Great start! One suggestion..."
- ✅ Suggest solutions: "You could try X or Y"
- ✅ Acknowledge good work: "Nice implementation of..."

**Don't**:
- ❌ Be vague: "This isn't right"
- ❌ Be discouraging: "This is terrible"
- ❌ Make demands: "Change this immediately"
- ❌ Bike-shed: Don't argue about trivial style choices

**Remember**: Most contributors are beginners. Be patient and helpful.

---

### High-Level Coding Standards

**Python** (`backend/`, `ml/`):
- Follow PEP 8
- Use type hints
- Write docstrings for functions
- Keep functions under 50 lines
- Use meaningful variable names

**JavaScript** (`extension/`):
- Use ES6+ features
- Prefer `const` over `let`, never `var`
- Use descriptive function names
- Add comments for complex logic
- Keep functions focused (single responsibility)

**General**:
- No hardcoded paths (use env vars)
- No magic numbers (use named constants)
- Handle errors gracefully
- Test edge cases
- Update docs when changing behavior

---

## 📊 Contribution-Ready Status

### Current State

✅ **8 Issues Ready** - Covering different skill levels  
✅ **Labels Defined** - Clear categorization system  
✅ **India Focus** - 3 issues specifically for Indian market  
✅ **Contributor Guide** - Step-by-step onboarding  
✅ **Maintainer Notes** - Review guidelines documented  

### Issue Breakdown by Difficulty

**Beginner** (5 issues):
- Naukri.com support
- Internshala support
- Error messages
- Demo GIF
- Dark mode

**Intermediate** (2 issues):
- Unit tests
- Keyboard shortcuts

**Research/Documentation** (1 issue):
- India scam patterns

### Issue Breakdown by Type

**Code** (5 issues):
- Extension features: 3
- Backend improvements: 1
- Testing: 1

**Non-Code** (3 issues):
- Documentation: 2
- Design: 1

### Regional Focus

**India-Specific** (3 issues):
- Explicitly labeled and prioritized
- Addresses major local job portals
- Documents local scam patterns

---

## 🎯 Next Steps for Repository Owner

### Before First Public Push

1. **Create Labels in GitHub**:
   ```
   Settings → Labels → New label
   (Use colors from table above)
   ```

2. **Create Issues**:
   - Copy-paste each issue template
   - Apply appropriate labels
   - Pin the "Naukri.com" issue (popular for Indian users)

3. **Set Up Discussions**:
   ```
   Settings → Features → Enable Discussions
   Create categories: General, Q&A, Ideas
   ```

4. **Add CODEOWNERS** (optional):
   ```
   # .github/CODEOWNERS
   * @yourusername
   /backend/ @yourusername
   /extension/ @yourusername
   ```

### First Week After Launch

- Respond to all new issues within 24 hours
- Welcome first-time contributors personally
- Merge first few PRs quickly (boost confidence)
- Star/watch repos of contributors (show appreciation)

### Ongoing Maintenance

- Review PRs weekly
- Add new "good first issues" monthly
- Update CONTRIBUTING.md based on common questions
- Celebrate contributors (credit in README)

---

## Summary

**We're ready for contributions!**

✅ **8 beginner-friendly issues** covering multiple skill levels  
✅ **Clear label strategy** for easy navigation  
✅ **India-focused opportunities** for local impact  
✅ **Comprehensive onboarding** for first-timers  
✅ **Maintainer guidelines** for consistent reviews  

**The repository is optimized for:**
- First-time open-source contributors
- Indian job seekers wanting to contribute locally
- Designers, writers, and testers (not just coders)
- Long-term community growth

**This project is ready to trend on GitHub.** 🚀
