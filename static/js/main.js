document.addEventListener('DOMContentLoaded', () => {
    const searchForm = document.getElementById('searchForm');
    const searchBtn = document.getElementById('searchBtn');
    const spinner = searchBtn.querySelector('.spinner-border');
    const resultsArea = document.getElementById('resultsArea');
    const loadingState = document.getElementById('loadingState');
    const welcomeState = document.getElementById('welcomeState');
    const universitiesList = document.getElementById('universitiesList');
    const searchSummary = document.getElementById('searchSummary');

    searchForm.addEventListener('submit', async (e) => {
        e.preventDefault();

        // Input Validation
        const budget = parseInt(document.getElementById('budget').value) || 0;
        if (budget < 0) {
            alert("Budget cannot be negative.");
            return;
        }

        // UI State: Loading
        searchBtn.disabled = true;
        spinner.classList.remove('d-none');
        welcomeState.classList.add('d-none');
        resultsArea.classList.add('d-none');
        loadingState.classList.remove('d-none');

        const data = {
            user_id: document.getElementById('userId').value,
            preferences: {
                preferred_countries: [document.getElementById('country').value],
                budget_max: parseInt(document.getElementById('budget').value) || 0,
                campus_setting: document.getElementById('campus').value
            }
        };

        try {
            const response = await fetch('/search_universities', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify(data)
            });

            const result = await response.json();

            if (result.success) {
                renderResults(result.data.report);
                loadingState.classList.add('d-none');
                resultsArea.classList.remove('d-none');
            } else {
                alert('Search failed: ' + (result.error || 'Unknown error'));
                loadingState.classList.add('d-none');
                welcomeState.classList.remove('d-none');
            }
        } catch (error) {
            console.error('Error:', error);
            alert('An error occurred. Check console for details.');
            loadingState.classList.add('d-none');
            welcomeState.classList.remove('d-none');
        } finally {
            searchBtn.disabled = false;
            spinner.classList.add('d-none');
        }
    });

    function renderResults(report) {
        searchSummary.textContent = `Found ${report.total_universities} universities based on your profile.`;
        universitiesList.innerHTML = '';

        report.universities.forEach(uni => {
            const col = document.createElement('div');
            col.className = 'col-md-6';

            let badgeClass = 'bg-secondary';
            if (uni.category === 'Safety') badgeClass = 'badge-safety';
            if (uni.category === 'Target') badgeClass = 'badge-target';
            if (uni.category === 'Reach') badgeClass = 'badge-reach';

            col.innerHTML = `
                <div class="card h-100 shadow-sm">
                    <div class="card-header d-flex justify-content-between align-items-center">
                        <h5 class="mb-0 text-truncate" title="${uni.name}">${uni.name}</h5>
                        <span class="badge ${badgeClass}">${uni.category}</span>
                    </div>
                    <div class="card-body">
                        <p class="small text-muted mb-2">
                            <i class="bi bi-geo-alt"></i> ${uni.location}, ${uni.country}
                        </p>
                        <div class="mb-3">
                            <span class="badge bg-light text-dark border">Match: ${uni.match_score}%</span>
                            <span class="badge bg-light text-dark border">$${uni.tuition.toLocaleString()}</span>
                            <span class="badge bg-light text-dark border">Accept: ${uni.acceptance_rate}%</span>
                        </div>
                        <p class="card-text small">${uni.why_fit}</p>
                        <button class="btn btn-sm btn-outline-primary mt-2" onclick="showDetails('${encodeURIComponent(JSON.stringify(uni))}')">View Details</button>
                    </div>
                </div>
            `;
            universitiesList.appendChild(col);
        });
    }

    // Export Logic
    document.getElementById('exportBtn').addEventListener('click', () => {
        window.print(); // Simple PDF export via browser print
    });

    // Make showDetails global
    window.showDetails = function (uniStr) {
        const uni = JSON.parse(decodeURIComponent(uniStr));
        const modalContent = document.getElementById('modalContent');
        modalContent.innerHTML = `
            <h4>${uni.name}</h4>
            <p><strong>Location:</strong> ${uni.location}, ${uni.country}</p>
            <hr>
            <div class="row">
                <div class="col-6"><strong>Tuition:</strong> $${uni.tuition.toLocaleString()}</div>
                <div class="col-6"><strong>Acceptance:</strong> ${uni.acceptance_rate}%</div>
                <div class="col-6"><strong>Match Score:</strong> ${uni.match_score}%</div>
                <div class="col-6"><strong>Category:</strong> ${uni.category}</div>
            </div>
            <hr>
            <h6>Why it's a fit:</h6>
            <p>${uni.why_fit}</p>
        `;
        const modal = new bootstrap.Modal(document.getElementById('detailsModal'));
        modal.show();
    };

    // Load history on tab click
    document.getElementById('pills-history-tab').addEventListener('shown.bs.tab', loadHistory);

    async function loadHistory() {
        const userId = document.getElementById('userId').value;
        const historyList = document.getElementById('historyList');
        historyList.innerHTML = '<div class="text-center p-3"><div class="spinner-border spinner-border-sm"></div> Loading...</div>';

        try {
            const response = await fetch(`/results/${userId}/history?limit=10`);
            const data = await response.json();

            historyList.innerHTML = '';
            if (data.history && data.history.length > 0) {
                data.history.forEach(item => {
                    const el = document.createElement('a');
                    el.className = 'list-group-item list-group-item-action';
                    el.innerHTML = `
                        <div class="d-flex w-100 justify-content-between">
                            <h6 class="mb-1">Search Results (${item.result_count} items)</h6>
                            <small>${new Date(item.timestamp).toLocaleString()}</small>
                        </div>
                        <p class="mb-1 small text-muted">User ID: ${item.user_id}</p>
                    `;
                    historyList.appendChild(el);
                });
            } else {
                historyList.innerHTML = '<div class="text-center p-3 text-muted">No history found.</div>';
            }
        } catch (error) {
            historyList.innerHTML = '<div class="text-danger p-3">Failed to load history.</div>';
        }
    }
});
