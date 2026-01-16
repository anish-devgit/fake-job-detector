/**
 * Popup Script - Fake Job Detector
 * Displays analysis results and handles user interactions
 */

// Risk level configurations
const RISK_CONFIG = {
  'LOW': {
    icon: '🟢',
    label: 'LOW RISK',
    color: '#10b981'
  },
  'MEDIUM': {
    icon: '🟡',
    label: 'MEDIUM RISK',
    color: '#f59e0b'
  },
  'HIGH': {
    icon: '🔴',
    label: 'HIGH RISK',
    color: '#ef4444'
  },
  'UNKNOWN': {
    icon: '⚪',
    label: 'UNKNOWN',
    color: '#6b7280'
  }
};

// Load and display analysis from storage
function loadAnalysis() {
  chrome.storage.local.get(['lastAnalysis'], (result) => {
    const loading = document.getElementById('loading');
    const noAnalysis = document.getElementById('no-analysis');
    const resultDiv = document.getElementById('result');

    loading.style.display = 'none';

    if (!result.lastAnalysis) {
      noAnalysis.style.display = 'block';
      return;
    }

    const analysis = result.lastAnalysis;
    
    // Check if analysis is recent (within 1 hour)
    const isRecent = (Date.now() - analysis.timestamp) < 3600000;
    
    if (!isRecent) {
      noAnalysis.style.display = 'block';
      return;
    }

    // Display result
    displayResult(analysis);
    resultDiv.style.display = 'block';
  });
}

// Display analysis result
function displayResult(analysis) {
  const config = RISK_CONFIG[analysis.risk_level] || RISK_CONFIG['UNKNOWN'];

  // Update risk badge
  document.getElementById('risk-icon').textContent = config.icon;
  document.getElementById('risk-level').textContent = config.label;
  document.getElementById('risk-level').style.color = config.color;
  
  const probability = (analysis.probability * 100).toFixed(1);
  document.getElementById('risk-probability').textContent = `${probability}% fraud probability`;

  // Update explanation
  document.getElementById('explanation').textContent = analysis.explanation || 'No explanation available.';

  // Update keywords
  if (analysis.suspicious_keywords && analysis.suspicious_keywords.length > 0) {
    const keywordsSection = document.getElementById('keywords-section');
    const keywordsContainer = document.getElementById('keywords');
    
    keywordsSection.style.display = 'block';
    keywordsContainer.innerHTML = analysis.suspicious_keywords
      .map(kw => `<span class="keyword">${kw}</span>`)
      .join('');
  }
}

// Re-analyze current page
document.getElementById('reanalyze')?.addEventListener('click', async () => {
  // Send message to content script to re-analyze
  const [tab] = await chrome.tabs.query({ active: true, currentWindow: true });
  
  chrome.tabs.sendMessage(tab.id, { action: 'reanalyze' }, (response) => {
    // Reload popup after short delay
    setTimeout(() => {
      window.location.reload();
    }, 1000);
  });
});

// Settings link
document.getElementById('settings')?.addEventListener('click', (e) => {
  e.preventDefault();
  // TODO: Open settings page
  alert('Settings coming soon!');
});

// Initialize
document.addEventListener('DOMContentLoaded', loadAnalysis);
