/**
 * Background Service Worker - Fake Job Detector
 * Handles extension installation and background tasks
 */

// Handle extension installation
chrome.runtime.onInstalled.addListener((details) => {
  if (details.reason === 'install') {
    console.log('Fake Job Detector installed!');
    
    // Set default settings
    chrome.storage.local.set({
      apiUrl: 'http://localhost:8000/analyze',
      autoAnalyze: true
    });
    
    // Open welcome page
    chrome.tabs.create({
      url: 'https://github.com/yourusername/fake-job-detector'
    });
  } else if (details.reason === 'update') {
    console.log('Fake Job Detector updated!');
  }
});

// Handle messages from content script
chrome.runtime.onMessage.addListener((request, sender, sendResponse) => {
  if (request.action === 'analyze') {
    // Handle analysis request if needed
    console.log('Analysis requested', request);
  }
  
  return true;
});

// Badge update based on risk level
chrome.storage.onChanged.addListener((changes, namespace) => {
  if (changes.lastAnalysis) {
    const analysis = changes.lastAnalysis.newValue;
    
    if (analysis && analysis.risk_level) {
      // Update extension badge
      const badgeConfig = {
        'LOW': { text: '✓', color: '#10b981' },
        'MEDIUM': { text: '!', color: '#f59e0b' },
        'HIGH': { text: '✗', color: '#ef4444' },
        'UNKNOWN': { text: '?', color: '#6b7280' }
      };
      
      const config = badgeConfig[analysis.risk_level] || badgeConfig['UNKNOWN'];
      
      chrome.action.setBadgeText({ text: config.text });
      chrome.action.setBadgeBackgroundColor({ color: config.color });
    }
  }
});
