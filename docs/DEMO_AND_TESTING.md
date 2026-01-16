# 🧪 Manual Testing & Demo Assets Guide

**Purpose**: This guide helps you test the Chrome extension manually and prepare demo assets for the README to build trust and showcase the project.

---

## Part 1: Manual Extension Testing

### Prerequisites

Before testing, ensure:
- ✅ ML model is trained (`python ml/train_model.py` completed)
- ✅ Backend is running (`cd backend && uvicorn main:app --reload`)
- ✅ Backend is accessible at `http://localhost:8000`

**Verify backend**:
```bash
curl http://localhost:8000/health
# Should return: {"status":"healthy","message":"API is running and model is loaded","model_loaded":true}
```

---

### Step-by-Step Testing Instructions

#### 1. Load the Extension

**Action**:
```
1. Open Google Chrome
2. Navigate to: chrome://extensions/
3. Enable "Developer mode" (toggle in top-right corner)
4. Click "Load unpacked" button
5. Navigate to: fake-job-detector/extension/
6. Click "Select Folder"
```

**Expected Result**:
- ✅ Extension card appears in the list
- ✅ Extension icon appears in Chrome toolbar (shield icon)
- ✅ No error messages displayed

**Common Issues**:
- ❌ "Manifest file is missing or unreadable" → Make sure you selected the `extension/` folder, not the root folder
- ❌ "Permission denied" → Close Chrome completely and try again

---

#### 2. Test on a Real Job Posting (LinkedIn)

**Action**:
```
1. Ensure backend is running (check terminal)
2. Open a new Chrome tab
3. Visit: https://www.linkedin.com/jobs/
4. Click on any job posting to open it
5. Wait 2-3 seconds after the page loads
```

**Expected Result**:
- ✅ A floating badge appears in the top-right area of the page
- ✅ Badge shows one of: 🟢 Looks Legit | 🟡 Suspicious | 🔴 High Scam Risk
- ✅ Badge has a subtle animation when it appears

**Visual Appearance**:
```
┌─────────────────────────────┐
│ 🟢 Looks Legit         ℹ️   │
└─────────────────────────────┘
```

**Common Issues**:
- ❌ Badge doesn't appear → Check browser console (F12) for errors
- ❌ "Failed to fetch" error → Backend is not running
- ❌ Badge appears but says "Analysis Failed" → Backend is not accessible

---

#### 3. Interact with the Badge

**Action**:
```
1. Click the ℹ️ (info) button on the badge
```

**Expected Result**:
- ✅ Badge expands to show details panel
- ✅ Details panel displays:
  - Fraud Probability: XX.X%
  - Suspicious Keywords (if any)
  - Explanation text
- ✅ Info button changes from ℹ️ to ✖️

**Expanded Badge Example**:
```
┌─────────────────────────────────────┐
│ 🟢 Looks Legit              ✖️      │
├─────────────────────────────────────┤
│ Fraud Probability:                  │
│ 12.4%                               │
│                                     │
│ This job posting appears legitimate │
│ based on our analysis.              │
└─────────────────────────────────────┘
```

---

#### 4. Test the Extension Popup

**Action**:
```
1. Click the extension icon in Chrome toolbar
```

**Expected Result**:
- ✅ Popup window opens (360px × 400px)
- ✅ Shows analysis of the current page (if on a job site)
- ✅ Displays "No Analysis Yet" message if not on a job posting

**Popup States**:

**State 1: No Analysis**
```
┌─────────────────────────────┐
│  🛡️ Fake Job Detector       │
│  AI-Powered Protection      │
├─────────────────────────────┤
│        🔍                    │
│   No Analysis Yet           │
│                             │
│   Navigate to a job posting │
│   on LinkedIn, Indeed, etc. │
└─────────────────────────────┘
```

**State 2: Analysis Complete**
```
┌─────────────────────────────┐
│  🛡️ Fake Job Detector       │
│  AI-Powered Protection      │
├─────────────────────────────┤
│  🟢 LOW RISK                │
│  15% fraud probability      │
├─────────────────────────────┤
│  Analysis:                  │
│  This job posting appears   │
│  legitimate based on our    │
│  analysis.                  │
└─────────────────────────────┘
```

---

#### 5. Test Error Handling (Backend Offline)

**Action**:
```
1. Stop the backend server (Ctrl+C in backend terminal)
2. Visit a job posting on LinkedIn
3. Wait 2-3 seconds
```

**Expected Result**:
- ✅ Badge still appears (doesn't crash)
- ✅ Badge shows: ⚪ Analysis Failed
- ✅ Clicking details shows helpful error message:
  ```
  Analysis service unavailable. Please ensure the 
  backend API is running (see README).
  ```

**Important**: The extension NEVER crashes the page, even when backend is down.

---

#### 6. Test Different Job Sites

**Supported Sites**:
1. LinkedIn: https://www.linkedin.com/jobs/
2. Indeed: https://www.indeed.com/
3. Glassdoor: https://www.glassdoor.com/Job/
4. Monster: https://www.monster.com/jobs/
5. ZipRecruiter: https://www.ziprecruiter.com/

**For each site**:
- ✅ Visit a job posting
- ✅ Verify badge appears
- ✅ Verify risk level makes sense
- ✅ Check that text extraction works (open details to see if keywords are relevant)

**Known Limitation**: If a site has recently redesigned, the CSS selectors may need updating.

---

### Testing Checklist

Use this checklist to verify everything works:

- [ ] Extension loads without errors in `chrome://extensions/`
- [ ] Extension icon appears in toolbar
- [ ] Backend server is running and healthy
- [ ] Badge appears on LinkedIn job posting
- [ ] Badge shows correct risk level (🟢/🟡/🔴)
- [ ] Clicking ℹ️ expands the details panel
- [ ] Details show probability and explanation
- [ ] Extension popup opens from toolbar
- [ ] Popup shows current analysis
- [ ] Badge appears with backend offline (shows "Analysis Failed")
- [ ] Error message is helpful and non-technical
- [ ] Extension works on at least 3 different job sites
- [ ] No console errors in browser DevTools

---

## Part 2: Demo Asset Plan

### Required Screenshots for README

To build trust and showcase functionality, capture these screenshots:

---

#### Screenshot 1: Extension Badge on Job Posting

**Where to Place**: After "How It Works" section in README

**What to Capture**:
- A real LinkedIn or Indeed job posting
- The floating badge visible in top-right
- Badge showing a clear risk level (prefer 🟢 or 🔴 for contrast)

**How to Capture**:
```
1. Visit a job posting
2. Wait for badge to appear
3. Use Chrome Developer Tools (F12) → Device Toolbar
4. Set viewport to 1920x1080
5. Take screenshot (Ctrl+Shift+P → "Capture screenshot")
6. Crop to show job posting area + badge
```

**Filename**: `demo_badge_appearance.png`

**Caption for README**:
```markdown
![Extension in action](docs/assets/demo_badge_appearance.png)
*The extension automatically analyzes job postings as you browse*
```

---

#### Screenshot 2: Expanded Badge Details

**Where to Place**: After Screenshot 1

**What to Capture**:
- Badge with details panel expanded
- Shows fraud probability
- Shows suspicious keywords (if any)
- Shows explanation text

**How to Capture**:
```
1. Click the ℹ️ button to expand details
2. Take screenshot focusing on the badge
3. Crop tightly around the badge component
```

**Filename**: `demo_badge_details.png`

**Caption for README**:
```markdown
![Detailed analysis](docs/assets/demo_badge_details.png)
*Click the badge to see why a job was flagged, including suspicious keywords*
```

---

#### Screenshot 3: High Risk Example

**Where to Place**: In "What This Does" section

**What to Capture**:
- A job posting that gets flagged as HIGH risk
- Badge showing 🔴 High Scam Risk
- Details panel showing high probability (>70%)
- Suspicious keywords visible

**How to Create**:
```
Option 1: Use real fake job posting from dataset
Option 2: Create a test HTML page with scam text
```

**Filename**: `demo_high_risk.png`

**Caption for README**:
```markdown
![High risk detection](docs/assets/demo_high_risk.png)
*The AI identifies suspicious patterns and explains exactly what triggered the alert*
```

---

#### Screenshot 4: Extension Popup

**Where to Place**: In "Tech Stack" or "Quick Start" section

**What to Capture**:
- Extension popup showing analysis results
- Clear risk level badge
- Probability percentage
- Explanation text

**How to Capture**:
```
1. Click extension icon in toolbar
2. Take screenshot of popup window
3. Ensure popup is fully visible
```

**Filename**: `demo_popup.png`

**Caption for README**:
```markdown
![Extension popup](docs/assets/demo_popup.png)
*Quick access to analysis results from the Chrome toolbar*
```

---

### Optional: Demo GIF/Video

**Purpose**: Show the complete user flow in motion

**Suggested Flow** (30-45 seconds):
```
1. Show Chrome with extension installed
2. Navigate to LinkedIn jobs page
3. Click on a job posting
4. Show page loading
5. Show badge appearing (2-3 second delay)
6. Click badge to expand details
7. Show risk level and keywords
8. Click extension icon to show popup
9. End with a "Protected" or thumbs up gesture
```

**Tools**:
- **Recording**: LICEcap (free, lightweight) or ScreenToGif
- **Editing**: ezgif.com for optimization
- **Resolution**: 1920x1080, scaled to 1280px width for README
- **Frame rate**: 15 fps (keeps file size down)
- **Duration**: 30-45 seconds max
- **File size**: Target <5MB (use ezgif to optimize)

**Filename**: `demo_workflow.gif`

**Where to Place**: Top of README, right after "How It Works" heading

**Caption for README**:
```markdown
![Demo workflow](docs/assets/demo_workflow.gif)
*The extension in action: automatic detection, instant feedback, clear explanations*
```

---

### Creating a Test HTML Page (Optional)

If you want to test without visiting real job sites:

**File**: `extension/test.html`

```html
<!DOCTYPE html>
<html>
<head>
  <title>Fake Job Posting - Test Page</title>
</head>
<body>
  <div class="job-details">
    <h1 class="job-title">URGENT HIRING! Work From Home - Easy Money!</h1>
    <div class="job-description">
      Make $5000 per week from the comfort of your home! 
      No experience needed! No degree required!
      
      Simply send a $50 registration fee to get started immediately.
      Guaranteed income! Act now before spots fill up!
      
      Contact us at: totally-legit-company@freemail.com
    </div>
  </div>
</body>
</html>
```

**How to Test**:
1. Save this file in `extension/` folder
2. Open it in Chrome: `file:///path/to/fake-job/extension/test.html`
3. The extension should analyze it (if you update manifest to allow `file://` URLs)

**Note**: You'll need to add `"matches": ["file:///*"]` to `manifest.json` content_scripts for this to work.

---

## Part 3: Error & Edge Cases Documentation

### Known Limitations

#### 1. Backend Must Be Running
**Issue**: Extension requires local backend to analyze jobs

**Behavior When Backend Is Down**:
- Badge appears showing ⚪ Analysis Failed
- Message: "Analysis service unavailable. Please ensure the backend API is running (see README)."
- Extension does NOT crash the page
- User can still browse normally

**User Fix**:
```bash
cd backend
uvicorn main:app --reload
```

---

#### 2. Site-Specific Selectors May Break
**Issue**: CSS selectors depend on site structure

**When This Happens**:
- Badge may not appear
- Text extraction fails
- Console shows: "Could not extract job text"

**User Fix**: Report the issue with:
- Site URL
- Screenshot
- Browser console errors

**Developer Fix**: Update selectors in `content.js` → `SITE_SELECTORS`

---

#### 3. Dynamic Content Loading
**Issue**: Some sites load content via AJAX/JavaScript

**Behavior**:
- Extension waits 2 seconds after page load
- May miss content that loads slower
- User might see "No analysis" initially

**User Workaround**: Refresh the page if badge doesn't appear

---

#### 4. Language Support
**Issue**: Model trained on English job postings only

**Behavior**:
- Non-English jobs get analyzed anyway
- Results may be inaccurate
- Risk level might not make sense

**Current Status**: English only
**Future Fix**: v2.0 will add multi-language support

---

#### 5. Privacy Considerations
**What We DON'T Do**:
- ❌ Don't store job posting text
- ❌ Don't track which jobs you view
- ❌ Don't send data to external servers (only localhost:8000)
- ❌ Don't collect personal information

**What We DO**:
- ✅ Cache last analysis result locally (for popup display)
- ✅ Log analysis requests in browser console (for debugging)
- ✅ Send job text to local API for analysis

---

### Graceful Error Handling Tests

Test these scenarios to verify error handling:

#### Test 1: Malformed Job Text
```
Expected: Badge shows LOW/MEDIUM risk with explanation
Actual: No crash, analysis completes
```

#### Test 2: Very Short Job Text
```
Input: "Job available"
Expected: LOW risk + "No valid text provided" message
Actual: Badge shows UNKNOWN or LOW risk
```

#### Test 3: Network Timeout
```
Simulate: Slow backend response
Expected: Badge shows "Analysis Failed" after timeout
Actual: User sees helpful error message
```

#### Test 4: Invalid API Response
```
Simulate: Backend returns malformed JSON
Expected: Badge shows "Analysis Failed"
Actual: Extension doesn't crash, shows error state
```

---

## Part 4: README Integration Points

### Where to Add Visuals in README

**Current README Structure** → **Add Visuals Here**:

```markdown
## How It Works

**Step 1**: You visit a job posting...
**Step 2**: The extension extracts the job text...
**Step 3**: Our AI analyzes it...
**Step 4**: A floating badge appears...

[ADD Screenshot 1: Badge Appearance]
[ADD Screenshot 2: Badge Details]
[OPTIONAL: ADD Demo GIF]

Click the badge to see exactly why...
```

---

```markdown
## What This Does

- 🟢 **Looks Legit** — Safe to apply
- 🟡 **Suspicious** — Exercise caution  
- 🔴 **High Scam Risk** — DO NOT APPLY

[ADD Screenshot 3: High Risk Example]

You also get:
✅ **Fraud probability percentage**
```

---

```markdown
## The AI Behind It

### Performance Metrics

[OPTIONAL: ADD Confusion Matrix Visualization]
[OPTIONAL: ADD ROC Curve Graph]
```

---

```markdown
## Quick Start

### Step 3: Install the Extension

[ADD Screenshot 4: Extension Popup or Installation]

1. Open Chrome and go to chrome://extensions/
```

---

### Suggested Captions

Copy-paste these into README where you add screenshots:

**For Badge Screenshot**:
```markdown
![Fake Job Detector in action](docs/assets/demo_badge_appearance.png)
*The extension works automatically — no button clicking required*
```

**For Details Panel**:
```markdown
![Detailed fraud analysis](docs/assets/demo_badge_details.png)
*See exactly which keywords triggered the fraud alert*
```

**For High Risk Example**:
```markdown
![High risk job posting detected](docs/assets/demo_high_risk.png)
*Red flags like "registration fee" and "guaranteed income" are instantly identified*
```

**For Demo GIF**:
```markdown
![Extension workflow demo](docs/assets/demo_workflow.gif)
*From job posting to fraud detection in under 3 seconds*
```

---

## Part 5: Final Testing Checklist

Before pushing to GitHub:

### Functionality
- [ ] Extension loads without errors
- [ ] Badge appears on 3+ different job sites
- [ ] High-risk jobs get flagged correctly
- [ ] Low-risk jobs pass correctly
- [ ] Error handling works (backend offline test)
- [ ] Popup displays analysis correctly

### Visual Polish
- [ ] Badge animation is smooth
- [ ] Colors are clear (🟢🟡🔴 distinct)
- [ ] Text is readable on all backgrounds
- [ ] Details panel is well-formatted
- [ ] Popup UI looks professional

### Demo Assets
- [ ] At least 2 screenshots captured
- [ ] Screenshots are high-quality (1920x1080+)
- [ ] Screenshots placed in `docs/assets/` folder
- [ ] README updated with image references
- [ ] Captions are clear and helpful

### Documentation
- [ ] CONTRIBUTING.md mentions how to test
- [ ] EXTENSION_GUIDE.md has troubleshooting section
- [ ] README has clear demo section
- [ ] All edge cases documented

---

## Quick Reference: Testing Flow

**5-Minute Test** (minimum viable):
```
1. Start backend → 30 seconds
2. Load extension → 30 seconds
3. Visit LinkedIn job → 1 minute
4. Verify badge appears → 1 minute
5. Test backend offline → 1 minute
6. Take 1 screenshot → 1 minute
Total: 5 minutes
```

**15-Minute Test** (recommended):
```
- Above 5-minute test
- Test 3 different job sites → 5 minutes
- Test popup functionality → 2 minutes
- Take 3 screenshots → 3 minutes
Total: 15 minutes
```

**30-Minute Test** (comprehensive):
```
- Above 15-minute test
- Test edge cases → 5 minutes
- Create demo GIF → 10 minutes
Total: 30 minutes
```

---

## Troubleshooting Guide

**Problem**: Badge doesn't appear  
**Solutions**:
1. Check backend is running: `curl http://localhost:8000/health`
2. Check browser console for errors (F12)
3. Reload the extension: `chrome://extensions/` → Reload button
4. Refresh the job posting page

---

**Problem**: Badge shows "Analysis Failed"  
**Solutions**:
1. Verify backend is running
2. Check that port 8000 is not blocked
3. Test backend manually: `curl -X POST http://localhost:8000/analyze -H "Content-Type: application/json" -d '{"text":"test"}'`

---

**Problem**: Risk level seems wrong  
**Note**: 
- Model is 97.5% accurate, not 100%
- Some false positives/negatives are expected
- Report suspicious cases via GitHub Issues

---

## Summary

**You now have**:
1. ✅ Step-by-step testing instructions
2. ✅ Clear expectations for each test
3. ✅ Demo asset plan with exact specifications
4. ✅ Error handling documentation
5. ✅ README integration guide

**Next steps**:
1. Follow the testing checklist
2. Capture 2-3 key screenshots
3. Update README with visuals
4. Push to GitHub with confidence

**You're ready to demo this project to the world.** 🚀
