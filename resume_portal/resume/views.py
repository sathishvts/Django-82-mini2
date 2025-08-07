from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, redirect
from .forms import ResumeForm
from .models import Resume

def resume_upload(request):
    if request.method == 'POST':
        form = ResumeForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('resume_list')
    else:
        form = ResumeForm()
    return render(request, 'resume/resume_form.html', {'form': form})

def resume_list(request):
    resumes = Resume.objects.all()
    return render(request, 'resume/resume_list.html', {'resumes': resumes})
