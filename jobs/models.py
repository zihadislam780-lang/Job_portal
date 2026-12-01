from django.db import models
from django.contrib.auth.models import AbstractUser
# Create your models here.

class CustomUser(AbstractUser):
    USER_TYPES = (
        ('recruiter','Recruiter'),
        ('jobseeker','Jobseeker'),
    )
    display_name = models.CharField(max_length=100)
    user_type = models.CharField(max_length=20,choices=USER_TYPES)

    def __str__(self):
        return self.username


class RecruiterProfile(models.Model):
    user = models.OneToOneField(CustomUser, on_delete=models.CASCADE)
    company_name = models.CharField(max_length=200)
    company_address = models.CharField(max_length=200)
    company_website = models.CharField(max_length=200, blank=True)
    company_description = models.TextField()

    def __str__(self):
            return self.company_name


class JobseekerProfile(models.Model):
    user = models.OneToOneField(CustomUser, on_delete=models.CASCADE)
    skills = models.CharField(max_length=500)
    resume = models.FileField(upload_to='resumes/')

    def __str__(self):
            return self.username


class Job(models.Model):
     recruiter = models.ForeignKey(CustomUser, on_delete=models.CASCADE)
     title = models.CharField(100)
     openings = models.ImageField()
     category = models.CharField(100)
     description = models.TextField()
     skills = models.CharField(500)
     posted_at = models.DateTimeField(auto_now_add=True)

     def __str__(self):
                 return self.title


class Application(models.Model):
      job = models.ForeignKey(Job, on_delete=models.CASCADE)
      jobseeker = models.ForeignKey(CustomUser, on_delete=models.CASCADE)
      applied_at = models.DateTimeField(auto_now_add=True)

      class Meta:
            unique_together = ('job','jobseeker')

      def __str__(self):
        return self.jobseeker.username + " -> " + self.job.title