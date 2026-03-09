/**
 * AI Career Assistant - Frontend JavaScript
 * 
 * Handles form submission, API calls, and results display.
 */

// Configuration
// For local development: http://localhost:8000
// For production (after Render deployment): https://your-backend-name.onrender.com
const API_BASE_URL = const API_URL = 'https://ai-career-assistant-production-d040.up.railway.app';
const API_ENDPOINT = `${API_BASE_URL}/api/career-plan`;

// DOM Elements
const careerForm = document.getElementById('careerForm');
const submitBtn = document.getElementById('submitBtn');
const loadingSection = document.getElementById('loadingSection');
const errorSection = document.getElementById('errorSection');
const errorMessage = document.getElementById('errorMessage');
const resultsSection = document.getElementById('resultsSection');
const careerPlanContent = document.getElementById('careerPlanContent');
const newPlanBtn = document.getElementById('newPlanBtn');

/**
 * Initialize the application
 */
document.addEventListener('DOMContentLoaded', () => {
    // Bind form submission
    careerForm.addEventListener('submit', handleFormSubmit);
    
    // Bind new plan button
    newPlanBtn.addEventListener('click', resetForm);
    
    // Log startup
    console.log('AI Career Assistant loaded');
    console.log('API endpoint:', API_ENDPOINT);
});

/**
 * Handle form submission
 * @param {Event} event 
 */
async function handleFormSubmit(event) {
    event.preventDefault();
    
    // Validate form
    if (!careerForm.checkValidity()) {
        careerForm.classList.add('was-validated');
        return;
    }
    
    // Collect form data
    const formData = {
        year: document.getElementById('year').value,
        cgpa: document.getElementById('cgpa').value.trim(),
        skills: document.getElementById('skills').value.trim(),
        interests: document.getElementById('interests').value.trim(),
        location: document.getElementById('location').value.trim()
    };
    
    // Show loading state
    showLoading();
    
    try {
        // Call API
        const result = await generateCareerPlan(formData);
        
        if (result.success) {
            showResults(result.career_plan);
        } else {
            showError(result.error || 'Failed to generate career plan');
        }
        
    } catch (error) {
        console.error('API Error:', error);
        showError(`API Error: ${error.message}. Is the backend running at ${API_BASE_URL}?`);
    }
}

/**
 * Call the backend API to generate career plan
 * @param {Object} profileData 
 * @returns {Promise<Object>}
 */
async function generateCareerPlan(profileData) {
    const response = await fetch(API_ENDPOINT, {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify(profileData)
    });
    
    if (!response.ok) {
        const errorData = await response.json().catch(() => ({}));
        throw new Error(errorData.detail || `HTTP ${response.status}: ${response.statusText}`);
    }
    
    return await response.json();
}

/**
 * Show loading state
 */
function showLoading() {
    // Hide form sections
    careerForm.classList.add('d-none');
    resultsSection.classList.add('d-none');
    errorSection.classList.add('d-none');
    
    // Show loading
    loadingSection.classList.remove('d-none');
    
    // Disable submit button
    submitBtn.disabled = true;
}

/**
 * Show error message
 * @param {string} message 
 */
function showError(message) {
    // Hide loading
    loadingSection.classList.add('d-none');
    
    // Show form
    careerForm.classList.remove('d-none');
    
    // Show error
    errorSection.classList.remove('d-none');
    errorMessage.textContent = message;
    
    // Re-enable button
    submitBtn.disabled = false;
    
    // Scroll to error
    errorSection.scrollIntoView({ behavior: 'smooth', block: 'center' });
}

/**
 * Show results
 * @param {string} careerPlanText 
 */
function showResults(careerPlanText) {
    // Hide loading
    loadingSection.classList.add('d-none');
    
    // Format and display content
    const formattedHtml = formatCareerPlan(careerPlanText);
    careerPlanContent.innerHTML = formattedHtml;
    
    // Show results
    resultsSection.classList.remove('d-none');
    
    // Re-enable button
    submitBtn.disabled = false;
    
    // Scroll to results
    resultsSection.scrollIntoView({ behavior: 'smooth', block: 'start' });
}

/**
 * Format the raw career plan text into HTML
 * @param {string} text 
 * @returns {string}
 */
function formatCareerPlan(text) {
    // Split into sections
    const lines = text.split('\n');
    let html = '';
    let inList = false;
    let listType = null;
    
    for (let i = 0; i < lines.length; i++) {
        let line = lines[i].trim();
        
        // Skip empty lines
        if (!line) {
            if (inList) {
                html += listType === 'ul' ? '</ul>' : '</ol>';
                inList = false;
                listType = null;
            }
            continue;
        }
        
        // Section headers (e.g., "OVERVIEW:", "CAREER PATH 1:")
        if (line.match(/^[A-Z][A-Z\s\d]+:$/)) {
            if (inList) {
                html += listType === 'ul' ? '</ul>' : '</ol>';
                inList = false;
                listType = null;
            }
            html += `<h4>${line.replace(':', '')}</h4>`;
            continue;
        }
        
        // Sub-headers (e.g., "Why This Fits:", "Skills to Learn:")
        if (line.match(/^[A-Z][A-Za-z\s]+:$/)) {
            if (inList) {
                html += listType === 'ul' ? '</ul>' : '</ol>';
                inList = false;
                listType = null;
            }
            html += `<h5>${line.replace(':', '')}</h5>`;
            continue;
        }
        
        // Bullet list items
        if (line.startsWith('- ') || line.startsWith('• ')) {
            if (!inList || listType !== 'ul') {
                if (inList) html += listType === 'ul' ? '</ul>' : '</ol>';
                html += '<ul>';
                inList = true;
                listType = 'ul';
            }
            html += `<li>${line.substring(2)}</li>`;
            continue;
        }
        
        // Numbered list items
        if (line.match(/^\d+\./)) {
            if (!inList || listType !== 'ol') {
                if (inList) html += listType === 'ul' ? '</ul>' : '</ol>';
                html += '<ol>';
                inList = true;
                listType = 'ol';
            }
            html += `<li>${line.replace(/^\d+\.\s*/, '')}</li>`;
            continue;
        }
        
        // Bold text (e.g., "Why This Fits:")
        if (line.includes(':') && !line.startsWith('-')) {
            const colonIndex = line.indexOf(':');
            const beforeColon = line.substring(0, colonIndex);
            const afterColon = line.substring(colonIndex + 1).trim();
            
            if (beforeColon && afterColon) {
                if (inList) {
                    html += listType === 'ul' ? '</ul>' : '</ol>';
                    inList = false;
                    listType = null;
                }
                html += `<p><strong>${beforeColon}:</strong> ${afterColon}</p>`;
                continue;
            }
        }
        
        // Regular paragraph
        if (inList) {
            html += listType === 'ul' ? '</ul>' : '</ol>';
            inList = false;
            listType = null;
        }
        html += `<p>${line}</p>`;
    }
    
    // Close any open list
    if (inList) {
        html += listType === 'ul' ? '</ul>' : '</ol>';
    }
    
    return html;
}

/**
 * Reset form to initial state
 */
function resetForm() {
    // Hide results
    resultsSection.classList.add('d-none');
    errorSection.classList.add('d-none');
    
    // Show form
    careerForm.classList.remove('d-none');
    
    // Clear form
    careerForm.reset();
    careerForm.classList.remove('was-validated');
    
    // Scroll to top
    window.scrollTo({ top: 0, behavior: 'smooth' });
}

/**
 * Utility: Escape HTML special characters
 * @param {string} text 
 * @returns {string}
 */
function escapeHtml(text) {
    const div = document.createElement('div');
    div.textContent = text;
    return div.innerHTML;
}
