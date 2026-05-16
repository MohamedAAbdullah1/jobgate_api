// ============================================================
// applied_jobs.js  –  Render and remove applied jobs
// ============================================================

const appliedJobs = [
    { title: 'Frontend Developer', company: 'Google',   location: 'Remote',          date: '2026-03-20', status: 'Pending'              },
    { title: 'Cloud Engineer',     company: 'Amazon',   location: 'Cairo, Egypt',    date: '2026-03-22', status: 'Accepted'             },
    { title: 'Data Analyst',       company: 'InsightAI',location: 'New York, USA',   date: '2026-03-25', status: 'Rejected'             },
    { title: 'Mobile Developer',   company: 'AppWorks', location: 'Berlin, Germany', date: '2026-04-01', status: 'Interview Scheduled'  },
];

const statusColors = {
    'Pending':              'color:#856404; background:#FFF3CD;',
    'Accepted':             'color:#155724; background:#D4EDDA;',
    'Rejected':             'color:#721c24; background:#F8D7DA;',
    'Interview Scheduled':  'color:#004085; background:#CCE5FF;',
};

document.addEventListener('DOMContentLoaded', function () {
    renderApplied();
});

function renderApplied() {
    const tbody = document.getElementById('appliedBody');
    tbody.innerHTML = '';

    if (appliedJobs.length === 0) {
        tbody.innerHTML = '<tr><td colspan="6" style="text-align:center;padding:32px;color:#999;">No applications yet.</td></tr>';
        return;
    }

    appliedJobs.forEach(function (job, index) {
        const style = statusColors[job.status] || '';
        const tr = document.createElement('tr');
        tr.innerHTML =
            '<td>' + escapeHtml(job.title)   + '</td>' +
            '<td>' + escapeHtml(job.company)  + '</td>' +
            '<td>' + escapeHtml(job.location) + '</td>' +
            '<td>' + escapeHtml(job.date)     + '</td>' +
            '<td><span style="padding:3px 10px;border-radius:12px;font-size:0.85em;font-weight:700;' + style + '">' + escapeHtml(job.status) + '</span></td>' +
            '<td><button class="btn-primary" style="padding:6px 14px;font-size:0.85em;" onclick="removeJob(' + index + ')">Remove</button></td>';
        tbody.appendChild(tr);
    });
}

function removeJob(index) {
    appliedJobs.splice(index, 1);
    renderApplied();
}

function escapeHtml(str) {
    return String(str)
        .replace(/&/g, '&amp;')
        .replace(/</g, '&lt;')
        .replace(/>/g, '&gt;')
        .replace(/"/g, '&quot;');
}
