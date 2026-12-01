from django.contrib import admin

# Register your models here.
from .models import *

admin.site.register(CustomUser)
admin.site.register(RecruiterProfile)
admin.site.register(JobseekerProfile)
admin.site.register(Job)
admin.site.register(Application)
