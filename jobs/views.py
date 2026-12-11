from django.shortcuts import render, redirect
from .models import *
from django.contrib.auth import authenticate,login,logout
from django.db.models import Q
# Create your views here.

def register_view(request):

    if request.method == 'POST':
        username = request.POST.get('username')
        display_name = request.POST.get('display_name')
        email = request.POST.get('email')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')
        user_type = request.POST.get('user_type')

        if password != confirm_password:
            return render(request,'register.html',{'error' :'Password does not match'})

        if CustomUser.objects.filter(username=username).exists():
            return render(request,'register.html', {'error' :'Username already exists'})

        CustomUser.objects.create_user(
            username=username,
            email=email,
            password=password,
            display_name=display_name,
            user_type=user_type
        )
        return redirect('login')

    return render(request,'register.html')


def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request,username=username,password=password)

        if user is not None :
            login(request, user)
            return redirect('home')
        else:
            return render(request, 'login.html', {'error' :'Wrong username or password'})

    return render(request, 'login.html')    


def logout_view(request):
    logout(request)
    return redirect('login')


def home(request):
    if not request.user.is_authenticated:
        return redirect('login')
    return render(request, 'home.html')


def profile_view(request):
    if not request.user.is_authenticated:
        return redirect('login')

    if request.user.user_type == 'recruiter':
        profile = RecruiterProfile.objects.filter(user=request.user).first()

        if request.method == 'POST':
            company_name = request.POST.get('company_name')
            company_address = request.POST.get('company_address')
            company_website = request.POST.get('company_website')
            company_description = request.POST.get('company_description')

            if profile is None:
                RecruiterProfile.objects.create(
                    user=request.user,
                    company_name=company_name,
                    company_address=company_address,
                    company_website=company_website,
                    company_description=company_description
                )

            else:
                profile.company_name = company_name 
                profile.company_address = company_address 
                profile.company_website = company_website 
                profile.company_description = company_description 
                profile.save()

            return redirect('profile')

        return render(request, 'recruiter_profile.html', {'profile' : profile})


    else:
        profile = JobseekerProfile.objects.filter(user=request.user).first()

        if request.method == 'POST':
            skills = request.POST.get('skills')
            resume = request.FILES.get('resume')

            if profile is None:
                JobseekerProfile.objects.create(
                    user=request.user,
                    skills=skills,
                    resume=resume
                )

            else:
                profile.skills=skills

                if resume is not None:
                    profile.resume=resume
                profile.save()

            return redirect('profile')
        return render(request, 'jobseeker_profile.html', {'profile': profile})    


def job_post(request):
    if not request.user.is_authenticated:
        return redirect('login')

    if request.user.user_type != 'recruiter':
        return redirect('home')

    if request.method == 'POST':
        title = request.POST.get('title')    
        openings = request.POST.get('openings')    
        category = request.POST.get('category')    
        description = request.POST.get('description')
        skills = request.POST.get('skills')

        Job.objects.create(
            recruiter=request.user,
            title=title,
            openings=openings,
            category=category,
            description=description,
            skills=skills
        )
        return redirect('my_jobs')

    return render(request,'job_post.html')


def my_jobs(request):
    if not request.user.is_authenticated:
            return redirect('login')

    if request.user.user_type != 'recruiter':
            return redirect('home')

    jobs = Job.objects.filter(recruiter=request.user)

    return render(request,'my_jobs.html',{'jobs':jobs})


def job_list(request):
    if not request.user.is_authenticated:
        return redirect('login')

    if request.user.user_type != 'jobseeker':
        return redirect('home')

    jobs = Job.objects.all()

    title = request.GET.get('title')
    skill = request.GET.get('skill')

    if title:
        jobs = jobs.filter(title__icontains=title)
    if skill:
        jobs = jobs.filter(skills__icontains=skill)

    applied_ids = []
    my_applications = Application.objects.filter(jobseeker=request.user)
    for app in my_applications:
        applied_ids.append(app.job.id)

    return render(request, 'job_list.html', {'jobs': jobs, 'applied_ids': applied_ids})


def apply(request, job_id):
    if not request.user.is_authenticated:
        return redirect('login')

    if request.user.user_type != 'jobseeker':
        return redirect('home')

    if request.method == 'POST':
        job = Job.objects.get(id=job_id)

        already_applied = Application.objects.filter(job=job, jobseeker=request.user).exists()
        if not already_applied:
            Application.objects.create(job=job, jobseeker=request.user)

    return redirect('my_applications')


def my_applications(request):
    if not request.user.is_authenticated:
        return redirect('login')

    if request.user.user_type != 'jobseeker':
        return redirect('home')

    applications = Application.objects.filter(jobseeker=request.user)
    return render(request, 'my_applications.html', {'applications': applications})


def skill_match(request):
    if not request.user.is_authenticated:
        return redirect('login')

    if request.user.user_type == 'jobseeker':
        profile = JobseekerProfile.objects.filter(user=request.user).first()
        matched_jobs = []

        if profile:
            my_skills = profile.skills.split(',')
            for job in Job.objects.all():
                for skill in my_skills:
                    if skill.strip().lower() in job.skills.lower():
                        matched_jobs.append(job)
                        break

        return render(request, 'skill_match.html', {'matched_jobs': matched_jobs})

    else:
        matches = []
        for job in Job.objects.filter(recruiter=request.user):
            for p in JobseekerProfile.objects.all():
                for skill in job.skills.split(','):
                    if skill.strip().lower() in p.skills.lower():
                        p.job_title = job.title
                        matches.append(p)
                        break

        return render(request, 'skill_match.html', {'matches': matches})