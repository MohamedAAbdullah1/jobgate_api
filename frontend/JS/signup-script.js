document.addEventListener('DOMContentLoaded', () => {
    const adminRadio = document.querySelector('input[value="admin"]');
    const seekerRadio = document.querySelector('input[value="seeker"]');
    const companyField = document.getElementById('companyField');
    const toggle = () => { companyField.style.display = adminRadio.checked ? 'block' : 'none'; };
    adminRadio.addEventListener('change', toggle);
    seekerRadio.addEventListener('change', toggle);
    document.getElementById('togglePassword').addEventListener('click', function() {
        const passInput = document.getElementById('password');
        passInput.type = passInput.type === 'password' ? 'text' : 'password';
        this.classList.toggle('fa-eye');
        this.classList.toggle('fa-eye-slash');
    });
});