# Chrome Extension Guide

## Installation

### Method 1: Load Unpacked (Development)

1. **Open Chrome Extensions Page**
   - Navigate to `chrome://extensions/`
   - Or: Menu → More Tools → Extensions

2. **Enable Developer Mode**
   - Toggle the "Developer mode" switch in the top-right corner

3. **Load the Extension**
   - Click "Load unpacked"
   - Navigate to the `fake-job-detector/extension` folder
   - Click "Select Folder"

4. **Verify Installation**
   - The Fake Job Detector icon should appear in your toolbar
   - If not visible, click the puzzle icon and pin it

### Method 2: Chrome Web Store (Coming Soon)

The extension will be available on the Chrome Web Store soon!

---

## Usage

### Automatic Analysis

The extension automatically analyzes job postings when you visit supported sites:

**Supported Job Sites:**
- ✅ LinkedIn
- ✅ Indeed
- ✅ Glassdoor
- ✅ Monster
- ✅ ZipRecruiter

**How it works:**
1. Navigate to any job posting on a supported site
2. Wait 2-3 seconds for analysis to complete
3. A floating badge appears showing the risk level

### Understanding the Badge

The badge displays color-coded risk levels:

#### 🟢 **Looks Legit** (LOW Risk)
- Fraud probability < 30%
- Job posting appears legitimate
- Safe to proceed with application

#### 🟡 **Suspicious** (MEDIUM Risk)
- Fraud probability 30-70%
- Some concerning characteristics detected
- Exercise caution, verify company details

#### 🔴 **High Scam Risk** (HIGH Risk)
- Fraud probability > 70%
- Strong fraud indicators present
- **Do not apply** - likely a scam

### Viewing Details

**Click the floating badge** to see:
- Exact fraud probability percentage
- Suspicious keywords found in the posting
- AI-generated explanation
- Detailed analysis breakdown

**Click the extension icon** (in toolbar) to see:
- Analysis of the current page
- Historical analysis (last 1 hour)
- Extension settings (coming soon)

---

## Features

### 1. Real-Time Analysis
- Instant job posting evaluation
- No manual input required
- Automatic page detection

### 2. Suspicious Keyword Detection
See exactly which terms triggered the fraud alert:
- "Urgent", "Act now"
- "Registration fee", "Advance payment"
- "Guaranteed income", "Easy money"
- And more...

### 3. Explainable AI
Unlike black-box systems, our extension tells you **why** a job was flagged:
- Clear explanations
- Specific keywords identified
- Transparent probability scores

### 4. Non-Intrusive Design
- Floating badge doesn't block content
- Collapsible details panel
- Minimal performance impact
- Works seamlessly with existing pages

---

## Troubleshooting

### Extension Not Working

**Problem:** Badge doesn't appear on job postings

**Solutions:**
1. Verify the backend API is running:
   ```bash
   curl http://localhost:8000/health
   ```
2. Check Chrome console for errors (F12 → Console)
3. Reload the extension:
   - Go to `chrome://extensions/`
   - Click the refresh icon on Fake Job Detector
4. Reload the job posting page

### "Analysis Failed" Message

**Problem:** Badge shows error message

**Causes:**
- Backend API not running
- Network connectivity issues
- Job posting format not recognized

**Solutions:**
1. Start the backend:
   ```bash
   cd backend
   uvicorn main:app --reload
   ```
2. Check API health: http://localhost:8000/health
3. Verify CORS settings in backend allow extension access

### Extension Not Detecting Job Postings

**Problem:** Extension doesn't activate on a job site

**Causes:**
- Site not supported
- Page structure changed
- Content loaded dynamically

**Solutions:**
1. Check if the site is supported (see list above)
2. Wait a few seconds for dynamic content to load
3. Refresh the page
4. Report the issue on GitHub with the site URL

### Performance Issues

**Problem:** Page loads slowly with extension enabled

**Solutions:**
1. The extension waits 2 seconds after page load - this is normal
2. Check your backend server performance
3. Ensure adequate system resources
4. Disable other extensions temporarily to isolate the issue

---

## Privacy & Security

### Data Collection
**We collect ZERO data:**
- No job searches tracked
- No browsing history stored
- No personal information collected
- All analysis happens locally

### API Communication
- Extension only communicates with your local API
- Job text sent to `localhost:8000` only
- No external servers involved
- No third-party analytics

### Permissions Explained

The extension requests these permissions:

| Permission | Why Needed |
|-----------|-----------|
| `activeTab` | Read job posting content on current page |
| `storage` | Cache analysis results locally |
| `host_permissions` | Inject analysis badge on job sites |

**We never:**
- Access your passwords or credentials
- Track your browsing history
- Share data with third parties
- Store job posting text

---

## Advanced Configuration

### Custom API Endpoint

To use a different API endpoint:

1. Open `extension/content.js`
2. Change the `API_URL` constant:
   ```javascript
   const API_URL = 'https://your-api-domain.com/analyze';
   ```
3. Reload the extension

### Adding New Job Sites

To add support for a new job site:

1. Open `extension/content.js`
2. Add selectors to `SITE_SELECTORS`:
   ```javascript
   'newsite.com': {
     title: '.job-title-selector',
     description: '.job-description-selector',
     container: '.job-container-selector'
   }
   ```
3. Update `manifest.json` host permissions:
   ```json
   "host_permissions": [
     "https://*.newsite.com/*"
   ]
   ```
4. Reload the extension and test

### Customizing Badge Position

To change badge position, edit `extension/content.css`:

```css
.fake-job-badge {
  position: fixed;
  top: 80px;    /* Change this */
  right: 20px;  /* Or this */
  /* ... */
}
```

---

## Keyboard Shortcuts (Coming Soon)

- `Alt+F` - Toggle badge visibility
- `Alt+A` - Re-analyze current page
- `Alt+D` - Show detailed analysis

---

## Known Limitations

1. **Site Coverage**: Only major job sites supported in v1.0
2. **Language**: English-only job postings
3. **Dynamic Content**: May miss job postings loaded via AJAX after analysis
4. **PDF/Images**: Cannot analyze job postings in PDF or image format

---

## Reporting Issues

Found a bug or have a suggestion?

1. **Check existing issues**: [GitHub Issues](https://github.com/yourusername/fake-job-detector/issues)
2. **Create a new issue**: Use the bug report template
3. **Include details**:
   - Chrome version
   - Extension version
   - Job site URL
   - Screenshots
   - Console errors (F12 → Console)

---

## Contributing

Want to improve the extension?

1. Fork the repository
2. Make your changes in the `extension/` folder
3. Test thoroughly on multiple job sites
4. Submit a pull request

See [CONTRIBUTING.md](../CONTRIBUTING.md) for detailed guidelines.

---

## FAQ

**Q: Does this work on mobile?**  
A: Not yet. Chrome extensions don't work on mobile. A mobile app is planned for v2.0.

**Q: Can I use this offline?**  
A: You need the backend API running, but no internet connection is required otherwise.

**Q: Is the extension free?**  
A: Yes! Completely free and open source.

**Q: How accurate is the detection?**  
A: Our model achieves 97.5% accuracy on test data, but no system is perfect. Always exercise caution.

**Q: Can I trust the "Looks Legit" rating?**  
A: It's a strong indicator, but always verify independently. Check company reviews, website, and contact information.

---

## Support

- **Documentation**: You're reading it! 📖
- **Issues**: [GitHub Issues](https://github.com/yourusername/fake-job-detector/issues)
- **Discussions**: [GitHub Discussions](https://github.com/yourusername/fake-job-detector/discussions)

---

**Stay safe out there! 🛡️**
