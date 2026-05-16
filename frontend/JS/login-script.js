document.addEventListener('DOMContentLoaded', () => {
    document.getElementById('togglePassword').addEventListener('click', function() {
        const passInput = document.getElementById('password');
        passInput.type = passInput.type === 'password' ? 'text' : 'password';
        this.classList.toggle('fa-eye');
        this.classList.toggle('fa-eye-slash');
    });
});