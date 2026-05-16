from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from .models import Job, Application
from .forms import JobForm
from accounts.models import User


def get_current_user(request):
    """Helper to get the logged-in user from session."""
    user_id = request.session.get('user_id')
    if user_id:
        try:
            return User.objects.get(username=user_id)
        except User.DoesNotExist:
            pass
    return None


def login_required_view(view_func):
    """Custom decorator that checks session-based login."""
    def wrapper(request, *args, **kwargs):
        if not request.session.get('user_id'):
            messages.error(request, 'Please log in to continue.')
            return redirect('login')
        return view_func(request, *args, **kwargs)
    wrapper.__name__ = view_func.__name__
    return wrapper


def available_jobs_view(request):
    jobs = Job.objects.all()
    title_filter = request.GET.get('title', '').strip()
    exp_filter = request.GET.get('experience', '').strip()

    if title_filter:
        jobs = jobs.filter(title__icontains=title_filter)
    if exp_filter:
        try:
            exp_value = int(exp_filter)
            jobs = jobs.filter(experience__lte=exp_value)
        except ValueError:
            pass

    return render(request, 'jobs/parts/available_jobs.html', {
        'jobs': jobs,
        'title_filter': title_filter,
        'exp_filter': exp_filter,
        'total_jobs': Job.objects.count(),
    })


def job_details_view(request, pk):
    job = get_object_or_404(Job, pk=pk)
    has_applied = False

    user = get_current_user(request)
    if user and user.is_job_seeker():
        has_applied = Application.objects.filter(user=user, job=job).exists()

    return render(request, 'jobs/parts/job_details.html', {
        'job': job,
        'has_applied': has_applied,
    })


@login_required_view
def apply_job_view(request, pk):
    user = get_current_user(request)
    job = get_object_or_404(Job, pk=pk)

    if not user.is_job_seeker():
        messages.error(request, 'Only job seekers can apply for jobs.')
        return redirect('job_details', pk=pk)

    if job.status != 'open':
        messages.error(request, 'This job is no longer accepting applications.')
        return redirect('job_details', pk=pk)

    application, created = Application.objects.get_or_create(
        user=user,
        job=job,
        defaults={'status': 'Pending'}
    )

    if created:
        messages.success(request, f'Your application for "{job.title}" has been submitted successfully!')
    else:
        messages.info(request, 'You have already applied for this job.')

    return redirect('applied_jobs')


def search_view(request):
    return render(request, 'jobs/parts/search.html')


@login_required_view
def my_jobs_view(request):
    user = get_current_user(request)

    if not user.is_company_admin():
        messages.error(request, 'Only employers can manage jobs.')
        return redirect('available_jobs')

    jobs = Job.objects.filter(posted_by=user)
    return render(request, 'jobs/parts/my_jobs.html', {'jobs': jobs})


@login_required_view
def add_job_view(request):
    user = get_current_user(request)

    if not user.is_company_admin():
        messages.error(request, 'Only employers can post jobs.')
        return redirect('available_jobs')

    if request.method == 'POST':
        form = JobForm(request.POST, user=user)
        if form.is_valid():
            job = form.save(commit=False)
            job.posted_by = user
            job.save()
            messages.success(request, f'Job "{job.title}" has been added successfully!')
            return redirect('my_jobs')
        else:
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f'{field}: {error}')
    else:
        form = JobForm(user=user)

    return render(request, 'jobs/parts/add_job.html', {'form': form, 'edit_mode': False, 'custom_user': user})


@login_required_view
def edit_job_view(request, pk):
    user = get_current_user(request)
    job = get_object_or_404(Job, pk=pk)

    if not user.is_company_admin() or job.posted_by != user:
        messages.error(request, 'You can only edit your own jobs.')
        return redirect('my_jobs')

    if request.method == 'POST':
        form = JobForm(request.POST, instance=job, user=user, edit_mode=True)
        if form.is_valid():
            form.save()
            messages.success(request, f'Job "{job.title}" has been updated successfully!')
            return redirect('my_jobs')
        else:
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f'{field}: {error}')
    else:
        form = JobForm(instance=job, user=user, edit_mode=True)

    return render(request, 'jobs/parts/add_job.html', {'form': form, 'edit_mode': True, 'job': job, 'custom_user': user})


@login_required_view
def delete_job_view(request, pk):
    user = get_current_user(request)
    job = get_object_or_404(Job, pk=pk)

    if not user.is_company_admin() or job.posted_by != user:
        messages.error(request, 'You can only delete your own jobs.')
        return redirect('my_jobs')

    if request.method == 'POST':
        job_title = job.title
        job.delete()
        messages.success(request, f'Job "{job_title}" has been deleted.')
        return redirect('my_jobs')

    return render(request, 'jobs/parts/delete_job_confirm.html', {'job': job})


@login_required_view
def applied_jobs_view(request):
    user = get_current_user(request)

    if not user.is_job_seeker():
        messages.error(request, 'Only job seekers can view applied jobs.')
        return redirect('available_jobs')

    applications = Application.objects.filter(user=user).select_related('job')
    return render(request, 'jobs/parts/applied_jobs.html', {'applications': applications})


@login_required_view
def job_applicants_view(request, pk):
    user = get_current_user(request)
    job = get_object_or_404(Job, pk=pk)

    if not user.is_company_admin() or job.posted_by != user:
        messages.error(request, 'You can only view applicants for your own jobs.')
        return redirect('my_jobs')

    applications = Application.objects.filter(job=job).select_related('user')
    return render(request, 'jobs/parts/job_applicants.html', {
        'job': job,
        'applications': applications,
    })


@login_required_view
def update_application_status_view(request, pk):
    user = get_current_user(request)
    application = get_object_or_404(Application, pk=pk)

    if not user.is_company_admin() or application.job.posted_by != user:
        messages.error(request, 'Not authorized.')
        return redirect('my_jobs')

    if request.method == 'POST':
        new_status = request.POST.get('status')
        valid_statuses = [s[0] for s in Application.STATUS_CHOICES]
        if new_status in valid_statuses:
            application.status = new_status
            application.save()
            messages.success(request, f'Status updated to "{new_status}".')
        else:
            messages.error(request, 'Invalid status.')

    return redirect('job_applicants', pk=application.job.pk)


@login_required_view
def remove_application_view(request, pk):
    user = get_current_user(request)
    application = get_object_or_404(Application, pk=pk, user=user)

    if request.method == 'POST':
        job_title = application.job.title
        application.delete()
        messages.success(request, f'Application for "{job_title}" has been removed.')
        return redirect('applied_jobs')

    return render(request, 'jobs/parts/remove_application_confirm.html', {'application': application})
