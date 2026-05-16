from django import forms
from .models import Job, Application, ContactMessage


class JobForm(forms.ModelForm):
    class Meta:
        model = Job
        fields = ['job_id', 'title', 'salary', 'company', 'status', 'description', 'experience', 'job_type', 'location']
        widgets = {
            'job_id': forms.TextInput(attrs={
                'placeholder': 'e.g. JOB-004',
                'id': 'job_id'
            }),
            'title': forms.TextInput(attrs={
                'placeholder': 'e.g. Frontend Engineer',
                'id': 'title'
            }),
            'salary': forms.NumberInput(attrs={
                'placeholder': 'e.g. 95000',
                'id': 'salary'
            }),
            'company': forms.TextInput(attrs={
                'placeholder': 'e.g. Google',
                'id': 'company'
            }),
            'status': forms.Select(attrs={'id': 'status'}),
            'description': forms.Textarea(attrs={
                'placeholder': 'Describe the job responsibilities...',
                'id': 'description',
                'rows': 5
            }),
            'experience': forms.NumberInput(attrs={
                'placeholder': 'e.g. 3',
                'id': 'experience',
                'min': 0
            }),
            'job_type': forms.Select(attrs={'id': 'job_type'}),
            'location': forms.TextInput(attrs={
                'placeholder': 'e.g. Cairo, Egypt or Remote',
                'id': 'location'
            }),
        }
        labels = {
            'job_id': 'Job ID',
            'title': 'Title',
            'salary': 'Salary (USD/year)',
            'company': 'Company Name',
            'status': 'Status',
            'description': 'Description',
            'experience': 'Years of Experience Required',
            'job_type': 'Job Type',
            'location': 'Location',
        }

    def clean_job_id(self):
        job_id = self.cleaned_data.get('job_id')
        if job_id:
            job_id = job_id.strip().upper()
        return job_id

    def __init__(self, *args, **kwargs):
        self.user = kwargs.pop('user', None)
        self.edit_mode = kwargs.pop('edit_mode', False)
        super().__init__(*args, **kwargs)

    def clean(self):
        cleaned_data = super().clean()
        if self.user and self.user.is_company_admin():
            if not cleaned_data.get('company'):
                cleaned_data['company'] = self.user.company_name or self.user.username
        return cleaned_data


class ApplicationForm(forms.ModelForm):
    class Meta:
        model = Application
        fields = []


class ContactForm(forms.ModelForm):
    class Meta:
        model = ContactMessage
        fields = ['name', 'email', 'subject', 'message']
        widgets = {
            'name': forms.TextInput(attrs={
                'id': 'fullName',
                'class': 'form-input',
                'required': True
            }),
            'email': forms.EmailInput(attrs={
                'id': 'emailAddress',
                'class': 'form-input',
                'required': True
            }),
            'subject': forms.Select(attrs={
                'id': 'inquiryType',
                'class': 'form-select'
            }),
            'message': forms.Textarea(attrs={
                'id': 'messageContent',
                'class': 'form-textarea',
                'rows': 5,
                'placeholder': 'How can we help you?'
            }),
        }
        labels = {
            'name': 'Full Name',
            'email': 'Email Address',
            'subject': 'Message Subject',
            'message': 'Message',
        }
