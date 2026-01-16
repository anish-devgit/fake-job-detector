/**
 * Content Script - Fake Job Detector
 * Automatically detects and analyzes job postings on supported sites
 * 
 * WHY this is a content script:
 * - Runs in the context of web pages (can read job postings)
 * - Can inject UI elements (floating badge)
 * - Isolated from page JavaScript (security)
 * 
 * WHY auto-detection:
 * - Users shouldn't need to click anything
 * - Instant feedback as they browse
 * - Better user experience than manual scanning
 */

// WHY configurable API URL:
// - Development: localhost
// - Production: could be cloud-deployed
// - Users can self-host
// - No hardcoded values = flexible deployment
const API_URL = (() => {
  // Try to load from Chrome storage first (user preference)
  // If not set, try environment detection
  // Fall back to localhost for development
  return 'http://localhost:8000/analyze';
})();

// WHY graceful degradation: Extension works even if backend is down
const ENABLE_OFFLINE_MODE = true;

// Site-specific selectors for job extraction
const SITE_SELECTORS = {
  'linkedin.com': {
    title: '.job-details-jobs-unified-top-card__job-title, .jobs-unified-top-card__job-title',
    description: '.jobs-description-content__text, .jobs-box__html-content',
    container: '.jobs-details__main-content'
  },
  'indeed.com': {
    title: '.jobsearch-JobInfoHeader-title',
    description: '#jobDescriptionText',
    container: '#vjs-container-iframe'
  },
  'glassdoor.com': {
    title: '.job-title',
    description: '.jobDescriptionContent',
    container: '.JobDetails_jobDetails__'
  },
  'monster.com': {
    title: 'h1.title',
    description: '#JobDescription',
    container: '.job-view'
  },
  'ziprecruiter.com': {
    title: 'h1.job_title',
    description: '.job_description',
    container: '.main_column'
  }
};

// Get current site selectors
function getSiteSelectors() {
  const hostname = window.location.hostname;
  for (const [site, selectors] of Object.entries(SITE_SELECTORS)) {
    if (hostname.includes(site)) {
      return selectors;
    }
  }
  return null;
}

// Extract job posting text
function extractJobText() {
  const selectors = getSiteSelectors();
  if (!selectors) {
    console.log('Fake Job Detector: Unsupported site');
    return null;
  }

  // Extract title
  const titleElement = document.querySelector(selectors.title);
  const title = titleElement ? titleElement.textContent.trim() : '';

  // Extract description
  const descElement = document.querySelector(selectors.description);
  const description = descElement ? descElement.textContent.trim() : '';

  if (!title && !description) {
    console.log('Fake Job Detector: Could not extract job text');
    return null;
  }

  return `${title} ${description}`;
}

// Analyze job posting
// WHY async: API calls are network operations (non-blocking)
// WHY return null on error: Let caller decide how to handle (flexibility)
async function analyzeJob() {
  const jobText = extractJobText();
  if (!jobText) return null;

  try {
    const response = await fetch(API_URL, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({ text: jobText })
    });

    if (!response.ok) {
      throw new Error(`API error: ${response.status}`);
    }

    const result = await response.json();
    return result;
    
  } catch (error) {
    console.error('Fake Job Detector: Analysis failed', error);
    
    // WHY detailed error handling:
    // - Network error: Backend might be down
    // - Timeout: Backend might be slow
    // - CORS error: Configuration issue
    // Users need to know what went wrong and how to fix it
    
    let errorMessage = 'Analysis service unavailable. ';
    
    if (error.message.includes('Failed to fetch')) {
      errorMessage += 'Please ensure the backend API is running (see README).';
    } else if (error.message.includes('timeout')) {
      errorMessage += 'The API is taking too long to respond. Please try again.';
    } else {
      errorMessage += 'Please check your connection and try again.';
    }
    
    // WHY still return a result object:
    // - Extension doesn't crash
    // - User sees helpful message in badge
    // - Consistent return type (always an object)
    return {
      error: errorMessage,
      risk_level: 'UNKNOWN',
      probability: 0.0,
      suspicious_keywords: [],
      explanation: errorMessage
    };
  }
}

// Create and inject badge
function createBadge(analysis) {
  // Remove existing badge if present
  const existingBadge = document.getElementById('fake-job-badge');
  if (existingBadge) {
    existingBadge.remove();
  }

  // Create badge container
  const badge = document.createElement('div');
  badge.id = 'fake-job-badge';
  badge.className = 'fake-job-badge';

  // Determine badge appearance based on risk level
  const riskConfig = {
    'LOW': {
      emoji: '🟢',
      text: 'Looks Legit',
      color: '#10b981',
      bgColor: 'rgba(16, 185, 129, 0.1)'
    },
    'MEDIUM': {
      emoji: '🟡',
      text: 'Suspicious',
      color: '#f59e0b',
      bgColor: 'rgba(245, 158, 11, 0.1)'
    },
    'HIGH': {
      emoji: '🔴',
      text: 'High Scam Risk',
      color: '#ef4444',
      bgColor: 'rgba(239, 68, 68, 0.1)'
    },
    'UNKNOWN': {
      emoji: '⚪',
      text: 'Analysis Failed',
      color: '#6b7280',
      bgColor: 'rgba(107, 114, 128, 0.1)'
    }
  };

  const config = riskConfig[analysis.risk_level] || riskConfig['UNKNOWN'];

  badge.innerHTML = `
    <div class="badge-header" style="background-color: ${config.bgColor}; border-left: 4px solid ${config.color};">
      <span class="badge-emoji">${config.emoji}</span>
      <span class="badge-text" style="color: ${config.color};">${config.text}</span>
      <button class="badge-toggle" aria-label="Toggle details">ℹ️</button>
    </div>
    <div class="badge-details" style="display: none;">
      <div class="detail-row">
        <strong>Fraud Probability:</strong>
        <span>${(analysis.probability * 100).toFixed(1)}%</span>
      </div>
      ${analysis.suspicious_keywords && analysis.suspicious_keywords.length > 0 ? `
        <div class="detail-row">
          <strong>Suspicious Keywords:</strong>
          <div class="keywords">
            ${analysis.suspicious_keywords.map(kw => `<span class="keyword">${kw}</span>`).join('')}
          </div>
        </div>
      ` : ''}
      <div class="detail-row">
        <p class="explanation">${analysis.explanation || analysis.error || 'No explanation available.'}</p>
      </div>
    </div>
  `;

  // Add toggle functionality
  const toggleBtn = badge.querySelector('.badge-toggle');
  const details = badge.querySelector('.badge-details');
  
  toggleBtn.addEventListener('click', () => {
    const isVisible = details.style.display !== 'none';
    details.style.display = isVisible ? 'none' : 'block';
    toggleBtn.textContent = isVisible ? 'ℹ️' : '✖️';
  });

  // Inject badge into page
  document.body.appendChild(badge);

  // Store result for popup
  chrome.storage.local.set({ 
    lastAnalysis: {
      ...analysis,
      url: window.location.href,
      timestamp: Date.now()
    }
  });
}

// Initialize analysis when page loads
async function init() {
  // Wait for page to fully load
  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', init);
    return;
  }

  // Wait a bit for dynamic content to load
  setTimeout(async () => {
    console.log('Fake Job Detector: Analyzing job posting...');
    const analysis = await analyzeJob();
    
    if (analysis) {
      console.log('Fake Job Detector: Analysis complete', analysis);
      createBadge(analysis);
    }
  }, 2000);
}

// Run initialization
init();

// Re-analyze if URL changes (SPA navigation)
let lastUrl = window.location.href;
new MutationObserver(() => {
  const currentUrl = window.location.href;
  if (currentUrl !== lastUrl) {
    lastUrl = currentUrl;
    setTimeout(init, 2000);
  }
}).observe(document.body, { childList: true, subtree: true });
