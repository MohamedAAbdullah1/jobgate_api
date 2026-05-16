// ============================================================
// add_job.js  –  Add / Edit a job and save to localStorage
// ============================================================

document.addEventListener('DOMContentLoaded', function () {

    const form = document.getElementById('jobForm');

    // ── Check if we are in EDIT mode ──────────────────────────
    const editId = localStorage.getItem('editJobId');
    if (editId !== null) {
        const jobs = getJobs();
        const job  = jobs.find(j => j.id === editId);
        if (job) {
            document.getElementById('pageTitle').textContent   = 'Edit Job';
            document.getElementById('job_id').value            = job.id;
            document.getElementById('job_id').readOnly         = true; 
            document.getElementById('title').value             = job.title;
            document.getElementById('salary').value            = job.salary;
            document.getElementById('company').value           = job.company;
            document.getElementById('status').value            = job.status;
            document.getElementById('description').value       = job.description;
            document.getElementById('experience').value        = job.experience;
            document.getElementById('submitBtn').value         = 'Save Changes';
        }
    }

    // ── Form submit ───────────────────────────────────────────
    form.addEventListener('submit', function (e) {
        e.preventDefault();

        if (!validateForm()) return;

        const jobData = {
            id:          document.getElementById('job_id').value.trim(),
            title:       document.getElementById('title').value.trim(),
            salary:      document.getElementById('salary').value.trim(),
            company:     document.getElementById('company').value.trim(),
            status:      document.getElementById('status').value,
            description: document.getElementById('description').value.trim(),
            experience:  document.getElementById('experience').value.trim(),
        };

        const jobs   = getJobs();
        const editId = localStorage.getItem('editJobId');

        if (editId !== null) {
            // UPDATE existing job
            const idx = jobs.findIndex(j => j.id === editId);
            if (idx !== -1) jobs[idx] = jobData;
            localStorage.removeItem('editJobId');
            showToast('Job updated successfully!');
        } else {
            // CHECK duplicate ID
            if (jobs.some(j => j.id === jobData.id)) {
                showError('job_id', 'This Job ID already exists.');
                return;
            }
            jobs.push(jobData);
            showToast('Job added successfully!');
        }

        saveJobs(jobs);

        // Redirect to My Jobs after short delay
        setTimeout(() => { window.location.href = 'my_jobs.html'; }, 1200);
    });

    // ── Reset clears error messages too ──────────────────────
    form.addEventListener('reset', function () {
        document.querySelectorAll('.error-msg').forEach(el => el.textContent = '');
        document.querySelectorAll('.input-error').forEach(el => el.classList.remove('input-error'));
        // If editing, also clear editJobId so reset becomes a fresh form
        // (keep editJobId so user can still cancel; only clear on submit)
    });
});

// ── Validation ────────────────────────────────────────────────
function validateForm() {
    let valid = true;

    const fields = [
        { id: 'job_id',      label: 'Job ID' },
        { id: 'title',       label: 'Title' },
        { id: 'salary',      label: 'Salary' },
        { id: 'company',     label: 'Company Name' },
        { id: 'description', label: 'Description' },
        { id: 'experience',  label: 'Years of Experience' },
    ];

    fields.forEach(f => {
        const el  = document.getElementById(f.id);
        const val = el.value.trim();
        if (!val) {
            showError(f.id, `${f.label} is required.`);
            valid = false;
        } else {
            clearError(f.id);
        }
    });

    return valid;
}

function showError(fieldId, msg) {
    const el  = document.getElementById(fieldId);
    const err = document.getElementById('err_' + fieldId);
    if (el)  el.classList.add('input-error');
    if (err) err.textContent = msg;
}

function clearError(fieldId) {
    const el  = document.getElementById(fieldId);
    const err = document.getElementById('err_' + fieldId);
    if (el)  el.classList.remove('input-error');
    if (err) err.textContent = '';
}

// ── localStorage helpers ──────────────────────────────────────
function getJobs() {
    return JSON.parse(localStorage.getItem('jobs') || '[]');
}

function saveJobs(jobs) {
    localStorage.setItem('jobs', JSON.stringify(jobs));
}

// ── Toast notification ────────────────────────────────────────
function showToast(msg) {
    let toast = document.getElementById('toast');
    if (!toast) {
        toast = document.createElement('div');
        toast.id = 'toast';
        toast.style.cssText = `
            position: fixed; bottom: 30px; left: 50%; transform: translateX(-50%);
            background: #007BFF; color: #fff; padding: 14px 32px;
            border-radius: 40px; font-family: 'Segoe UI', sans-serif;
            font-size: 1em; font-weight: bold; z-index: 9999;
            box-shadow: 0 4px 20px rgba(0,123,255,0.3);
            opacity: 0; transition: opacity 0.3s;
        `;
        document.body.appendChild(toast);
    }
    toast.textContent = msg;
    toast.style.opacity = '1';
    setTimeout(() => { toast.style.opacity = '0'; }, 1000);
}
