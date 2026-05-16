// ============================================================
// my_jobs.js  –  Display, Delete, and Edit jobs from localStorage
// ============================================================

// Seed data shown the first time (before any jobs are added by the user)
const SEED_JOBS = [
    { id: 'JOB-001', title: 'Product Designer',   salary: '110000', company: 'HP',     status: 'open',   description: 'Design core product UI',  experience: '5' },
    { id: 'JOB-002', title: 'Frontend Engineer',  salary: '95000',  company: 'Google', status: 'open',   description: 'Build UI components',      experience: '3' },
    { id: 'JOB-003', title: 'Marketing Manager',  salary: '80000',  company: 'Nvidia', status: 'closed', description: 'Manage brand campaigns',   experience: '4' },
];

document.addEventListener('DOMContentLoaded', function () {

    // Seed localStorage the very first time
    if (localStorage.getItem('jobs') === null) {
        localStorage.setItem('jobs', JSON.stringify(SEED_JOBS));
    }

    renderTable();
});

// ── Render ────────────────────────────────────────────────────
function renderTable() {
    const jobs  = getJobs();
    const tbody = document.getElementById('jobsTableBody');
    tbody.innerHTML = '';

    if (jobs.length === 0) {
        tbody.innerHTML = `
            <tr>
                <td colspan="8" style="text-align:center; padding:30px; color:#999;">
                    No jobs yet. <a href="add_job.html" style="color:#007BFF;">Add your first job →</a>
                </td>
            </tr>`;
        return;
    }

    jobs.forEach(function (job) {
        const statusBadge = job.status === 'open'
            ? `<span class="badge-open">Open</span>`
            : `<span class="badge-closed">Closed</span>`;

        const tr = document.createElement('tr');
        tr.innerHTML = `
            <td>${escapeHtml(job.id)}</td>
            <td>${escapeHtml(job.title)}</td>
            <td>$${Number(job.salary).toLocaleString()}</td>
            <td>${escapeHtml(job.company)}</td>
            <td>${statusBadge}</td>
            <td>${escapeHtml(job.description)}</td>
            <td>${escapeHtml(job.experience)} years</td>
            <td>
                <a class="action-edit"   href="#" onclick="editJob('${escapeHtml(job.id)}'); return false;">Edit</a>
                <a class="action-delete" href="#" onclick="deleteJob('${escapeHtml(job.id)}'); return false;">Delete</a>
            </td>
        `;
        tbody.appendChild(tr);
    });
}

// ── Edit ──────────────────────────────────────────────────────
function editJob(id) {
    localStorage.setItem('editJobId', id);
    window.location.href = 'add_job.html';
}

// ── Delete ────────────────────────────────────────────────────
function deleteJob(id) {
    if (!confirm(`Delete job "${id}"? This cannot be undone.`)) return;

    let jobs = getJobs();
    jobs     = jobs.filter(j => j.id !== id);
    saveJobs(jobs);
    renderTable();
    showToast('Job deleted.');
}

// ── localStorage helpers ──────────────────────────────────────
function getJobs() {
    return JSON.parse(localStorage.getItem('jobs') || '[]');
}

function saveJobs(jobs) {
    localStorage.setItem('jobs', JSON.stringify(jobs));
}

// ── Security: prevent XSS ────────────────────────────────────
function escapeHtml(str) {
    return String(str)
        .replace(/&/g, '&amp;')
        .replace(/</g, '&lt;')
        .replace(/>/g, '&gt;')
        .replace(/"/g, '&quot;');
}

// ── Toast notification ────────────────────────────────────────
function showToast(msg) {
    let toast = document.getElementById('toast');
    if (!toast) {
        toast = document.createElement('div');
        toast.id = 'toast';
        toast.style.cssText = `
            position: fixed; bottom: 30px; left: 50%; transform: translateX(-50%);
            background: #DC3545; color: #fff; padding: 14px 32px;
            border-radius: 40px; font-family: 'Segoe UI', sans-serif;
            font-size: 1em; font-weight: bold; z-index: 9999;
            box-shadow: 0 4px 20px rgba(220,53,69,0.3);
            opacity: 0; transition: opacity 0.3s;
        `;
        document.body.appendChild(toast);
    }
    toast.textContent = msg;
    toast.style.opacity = '1';
    setTimeout(() => { toast.style.opacity = '0'; }, 1200);
}
