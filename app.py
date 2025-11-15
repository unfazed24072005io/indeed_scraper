import utils.http_session
import utils.transport
import utils.session
from flask import Flask, request, jsonify
import requests
import json
from datetime import datetime

app = Flask(__name__)

class JSearchScraper:
    def __init__(self):
        self.api_key = "46d4c0a3e3msh1d9f28d649bb61ep10e66cjsn36d79d3f5430"
        self.headers = {
            "X-RapidAPI-Key": self.api_key,
            "X-RapidAPI-Host": "jsearch.p.rapidapi.com"
        }
    
    def search_jobs(self, query, location="", page=1, num_pages=1):
        url = "https://jsearch.p.rapidapi.com/search"
        
        search_query = f"{query}"
        if location:
            search_query += f" in {location}"
            
        params = {
            "query": search_query,
            "page": str(page),
            "num_pages": str(num_pages),
            "country": "us",
            "date_posted": "all"
        }
        
        try:
            response = requests.get(url, headers=self.headers, params=params, timeout=30)
            
            if response.status_code == 200:
                data = response.json()
                return {"success": True, "data": data}
            else:
                return {"success": False, "error": f"API Error: {response.status_code}"}
                
        except Exception as e:
            return {"success": False, "error": f"Request failed: {str(e)}"}

scraper = JSearchScraper()

@app.route('/')
def home():
    return '''
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>JobSearch Elite</title>
        <script src="https://cdn.tailwindcss.com"></script>
        <link href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css" rel="stylesheet">
        <style>
            .gradient-bg {
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            }
            .job-card {
                transition: all 0.3s ease;
                border: 1px solid #e5e7eb;
            }
            .job-card:hover {
                transform: translateY(-1px);
                box-shadow: 0 4px 12px rgba(0,0,0,0.08);
                border-color: #667eea;
            }
            .fade-in {
                animation: fadeIn 0.4s ease-in;
            }
            @keyframes fadeIn {
                from { opacity: 0; transform: translateX(-10px); }
                to { opacity: 1; transform: translateX(0); }
            }
            .horizontal-grid {
                display: grid;
                grid-template-columns: 2fr 1.5fr 1fr 1fr auto;
                align-items: center;
                gap: 1.5rem;
                padding: 1rem 1.5rem;
            }
            @media (max-width: 1024px) {
                .horizontal-grid {
                    grid-template-columns: 1fr;
                    gap: 0.5rem;
                    text-align: left;
                }
            }
            .compact-form .form-group {
                margin-bottom: 0.75rem;
            }
            .compact-form input, .compact-form select {
                padding: 0.5rem 0.75rem;
                font-size: 0.875rem;
            }
        </style>
    </head>
    <body class="bg-gray-50 min-h-screen">
        <!-- Header -->
        <div class="gradient-bg text-white py-6">
            <div class="container mx-auto px-4 text-center">
                <h1 class="text-3xl font-bold mb-1">Job Hunters</h1>
            </div>
        </div>

        <!-- Ultra Sleek Search Form -->
        <div class="container mx-auto px-4 -mt-4">
            <div class="bg-white rounded-lg shadow-sm border border-gray-200 p-4 max-w-6xl mx-auto">
                <form id="searchForm" class="compact-form">
                    <div class="grid grid-cols-1 lg:grid-cols-6 gap-3 items-end">
                        <!-- Job Title -->
                        <div>
                            <label class="block text-xs font-semibold text-gray-600 mb-1 uppercase tracking-wide">
                                Job Title
                            </label>
                            <input type="text" id="query" placeholder="Software Engineer" 
                                   class="w-full px-3 py-2 border border-gray-300 rounded focus:ring-1 focus:ring-blue-500 focus:border-blue-500 text-sm" required>
                        </div>

                        <!-- Department -->
                        <div>
                            <label class="block text-xs font-semibold text-gray-600 mb-1 uppercase tracking-wide">
                                Department
                            </label>
                            <input type="text" id="department" placeholder="Engineering, Marketing" 
                                   class="w-full px-3 py-2 border border-gray-300 rounded focus:ring-1 focus:ring-blue-500 focus:border-blue-500 text-sm">
                        </div>

                        <!-- Location -->
                        <div>
                            <label class="block text-xs font-semibold text-gray-600 mb-1 uppercase tracking-wide">
                                Location
                            </label>
                            <input type="text" id="location" placeholder="City, State" 
                                   class="w-full px-3 py-2 border border-gray-300 rounded focus:ring-1 focus:ring-blue-500 focus:border-blue-500 text-sm">
                        </div>

                        <!-- Number of Leads -->
                        <div>
                            <label class="block text-xs font-semibold text-gray-600 mb-1 uppercase tracking-wide">
                                Leads Count
                            </label>
                            <select id="limit" class="w-full px-3 py-2 border border-gray-300 rounded focus:ring-1 focus:ring-blue-500 text-sm">
                                <option value="10">10 leads</option>
                                <option value="25">25 leads</option>
                                <option value="50">50 leads</option>
                                <option value="100">100 leads</option>
                            </select>
                        </div>

                        <!-- Start & End Pages -->
                        <div class="grid grid-cols-2 gap-2">
                            <div>
                                <label class="block text-xs font-semibold text-gray-600 mb-1 uppercase tracking-wide">
                                    Start Page
                                </label>
                                <input type="number" id="startPage" value="1" min="1" 
                                       class="w-full px-3 py-2 border border-gray-300 rounded focus:ring-1 focus:ring-blue-500 text-sm">
                            </div>
                            <div>
                                <label class="block text-xs font-semibold text-gray-600 mb-1 uppercase tracking-wide">
                                    End Page
                                </label>
                                <input type="number" id="endPage" value="1" min="1" 
                                       class="w-full px-3 py-2 border border-gray-300 rounded focus:ring-1 focus:ring-blue-500 text-sm">
                            </div>
                        </div>

                        <!-- Search Button -->
                        <div>
                            <button type="submit" class="w-full bg-blue-600 hover:bg-blue-700 text-white py-2 px-4 rounded text-sm font-semibold transition duration-200 whitespace-nowrap">
                                Search Jobs
                            </button>
                        </div>
                    </div>
                </form>
            </div>
        </div>

        <!-- Loading -->
        <div id="loading" class="hidden text-center py-8">
            <div class="inline-flex items-center space-x-2">
                <div class="animate-spin rounded-full h-5 w-5 border-b-2 border-blue-600"></div>
                <span class="text-gray-600 text-sm">Fetching job leads...</span>
            </div>
        </div>

        <!-- Results -->
        <div id="results" class="hidden container mx-auto px-4 py-6">
            <div class="flex justify-between items-center mb-4">
                <h2 id="resultsTitle" class="text-xl font-bold text-gray-800">Job Leads</h2>
                <div id="resultsCount" class="text-gray-600 text-sm font-medium bg-blue-50 px-3 py-1 rounded-full"></div>
            </div>
            
            <!-- Results Header -->
            <div class="bg-gray-50 rounded-t-lg border-b border-gray-200 hidden lg:grid horizontal-grid text-xs font-semibold text-gray-600 uppercase tracking-wide">
                <div>JOB TITLE & COMPANY</div>
                <div>LOCATION</div>
                <div>DEPARTMENT</div>
                <div>POSTED DATE</div>
                <div class="text-center">ACTION</div>
            </div>
            
            <div id="jobsContainer" class="bg-white rounded-b-lg shadow-sm"></div>
        </div>

        <!-- Error -->
        <div id="error" class="hidden container mx-auto px-4 py-6">
            <div class="bg-red-50 border border-red-200 rounded-lg p-3 text-center">
                <i class="fas fa-exclamation-circle text-red-500 mr-2"></i>
                <span id="errorText" class="text-red-700 text-sm"></span>
            </div>
        </div>

        <script>
            let currentJobs = [];

            document.getElementById('searchForm').addEventListener('submit', async (e) => {
                e.preventDefault();
                
                const query = document.getElementById('query').value.trim();
                const department = document.getElementById('department').value.trim();
                const location = document.getElementById('location').value.trim();
                const limit = document.getElementById('limit').value;
                const startPage = document.getElementById('startPage').value;
                const endPage = document.getElementById('endPage').value;
                
                if (!query) return;
                
                showLoading();
                hideResults();
                hideError();
                
                try {
                    const response = await fetch('/search', {
                        method: 'POST',
                        headers: {'Content-Type': 'application/json'},
                        body: JSON.stringify({ 
                            query, 
                            department,
                            location, 
                            limit: parseInt(limit),
                            start_page: parseInt(startPage),
                            end_page: parseInt(endPage)
                        })
                    });
                    
                    const data = await response.json();
                    
                    if (data.success) {
                        currentJobs = data.jobs;
                        displayResults(data);
                    } else {
                        showError(data.error);
                    }
                    
                } catch (error) {
                    showError('Network error: ' + error.message);
                } finally {
                    hideLoading();
                }
            });

            function displayResults(data) {
                const resultsTitle = document.getElementById('resultsTitle');
                const resultsCount = document.getElementById('resultsCount');
                
                resultsTitle.textContent = `Job Leads`;
                resultsCount.textContent = `${data.total_results} results`;
                
                const jobsContainer = document.getElementById('jobsContainer');
                jobsContainer.innerHTML = '';
                
                if (data.jobs.length === 0) {
                    jobsContainer.innerHTML = `
                        <div class="text-center py-12 rounded-lg border border-gray-200">
                            <i class="fas fa-search text-gray-300 text-4xl mb-3"></i>
                            <h3 class="text-lg text-gray-600 mb-1">No job leads found</h3>
                            <p class="text-gray-500 text-sm">Adjust your search criteria</p>
                        </div>
                    `;
                } else {
                    data.jobs.forEach((job, index) => {
                        const location = [job.job_city, job.job_state].filter(Boolean).join(', ') || 'Remote';
                        const department = job.department || job.job_employment_type || 'Not specified';
                        const postedDate = job.job_posted_at_datetime_utc ? 
                            new Date(job.job_posted_at_datetime_utc).toLocaleDateString() : 'Recent';
                        
                        const jobCard = document.createElement('div');
                        jobCard.className = 'job-card fade-in border-b border-gray-100 last:border-b-0';
                        jobCard.style.animationDelay = `${index * 0.05}s`;
                        
                        jobCard.innerHTML = `
                            <div class="horizontal-grid text-sm">
                                <!-- Job Title & Company -->
                                <div class="min-w-0">
                                    <div class="font-semibold text-gray-900 truncate">${job.job_title}</div>
                                    <div class="text-blue-600 truncate text-xs">${job.employer_name}</div>
                                </div>
                                
                                <!-- Location -->
                                <div class="text-gray-600">
                                    <div class="flex items-center">
                                        <i class="fas fa-map-marker-alt mr-1 text-xs text-gray-400"></i>
                                        <span class="truncate">${location}</span>
                                    </div>
                                </div>
                                
                                <!-- Department -->
                                <div class="text-gray-600">
                                    <span class="bg-gray-100 text-gray-700 px-2 py-1 rounded text-xs">${department}</span>
                                </div>
                                
                                <!-- Posted Date -->
                                <div class="text-gray-500 text-xs">
                                    ${postedDate}
                                </div>
                                
                                <!-- Action -->
                                <div class="text-center">
                                    <a href="${job.job_apply_link}" target="_blank" 
                                       class="inline-block bg-green-600 hover:bg-green-700 text-white px-3 py-1.5 rounded text-xs font-medium transition duration-200 whitespace-nowrap">
                                        Apply
                                    </a>
                                </div>
                            </div>
                        `;
                        
                        jobsContainer.appendChild(jobCard);
                    });
                }
                
                showResults();
            }

            function showLoading() {
                document.getElementById('loading').classList.remove('hidden');
            }

            function hideLoading() {
                document.getElementById('loading').classList.add('hidden');
            }

            function showResults() {
                document.getElementById('results').classList.remove('hidden');
            }

            function hideResults() {
                document.getElementById('results').classList.add('hidden');
            }

            function showError(message) {
                document.getElementById('errorText').textContent = message;
                document.getElementById('error').classList.remove('hidden');
            }

            function hideError() {
                document.getElementById('error').classList.add('hidden');
            }
        </script>
    </body>
    </html>
    '''

@app.route('/search', methods=['POST'])
def search_jobs():
    try:
        data = request.json
        query = data.get('query', '')
        department = data.get('department', '')
        location = data.get('location', '')
        limit = data.get('limit', 25)
        start_page = data.get('start_page', 1)
        end_page = data.get('end_page', 1)
        
        # Build search query with department
        search_query = query
        if department:
            search_query += f" {department}"
        
        # Calculate number of pages to fetch
        num_pages = min(end_page - start_page + 1, 3)
        
        all_jobs = []
        
        for page in range(start_page, start_page + num_pages):
            result = scraper.search_jobs(search_query, location, page=page, num_pages=1)
            
            if result["success"]:
                api_data = result["data"]
                jobs_data = api_data.get("data", [])
                
                for job in jobs_data:
                    processed_job = {
                        'job_title': job.get('job_title', 'N/A'),
                        'employer_name': job.get('employer_name', 'N/A'),
                        'job_city': job.get('job_city', ''),
                        'job_state': job.get('job_state', ''),
                        'job_apply_link': job.get('job_apply_link', '#'),
                        'job_employment_type': job.get('job_employment_type'),
                        'job_posted_at_datetime_utc': job.get('job_posted_at_datetime_utc'),
                        'department': department  # Use the department from search
                    }
                    all_jobs.append(processed_job)
                
                if len(all_jobs) >= limit:
                    all_jobs = all_jobs[:limit]
                    break
            else:
                continue
        
        return jsonify({
            'success': True,
            'jobs': all_jobs[:limit],
            'total_results': len(all_jobs[:limit]),
            'query': query,
            'department': department,
            'location': location
        })
        
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

if __name__ == '__main__':
    print("🚀 Starting JobSearch Elite...")
    print("🌐 Open: http://localhost:5000")
    app.run(debug=True, host='0.0.0.0', port=5000)