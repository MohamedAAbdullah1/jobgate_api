from django.db import models
from django.contrib.auth.hashers import make_password, check_password
import secrets
# Create your models here.

class User(models.Model):
    ROLE_CHOICES = [
            ('jobseeker', 'Job Seeker'),
            ('employer', 'Employer'),
        ]
    username = models.CharField(max_length=100, primary_key=True)
    email = models.EmailField(unique=True)
    password = models.CharField(max_length=128)
    role = models.CharField(max_length=100, choices=ROLE_CHOICES, default='jobseeker')
    company_name = models.CharField(max_length=200, blank=True, null=True)
    cv = models.FileField(upload_to='cv/', blank=True, null=True)
    
    reset_token = models.CharField(max_length=64, blank=True, null=True)

    def set_password(self, raw_password):
        self.password = make_password(raw_password)

    def check_password(self, raw_password):
        return check_password(raw_password, self.password)

    def is_job_seeker(self):
        return self.role == 'jobseeker'

    def is_company_admin(self):
        return self.role == 'employer'

    def __str__(self):
        return self.username
        
    def generate_reset_token(self):
        self.reset_token = secrets.token_hex(32) 
        self.save()
        return self.reset_token
