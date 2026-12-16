from django.shortcuts import render
from .models import SiteContent, Project, Skill, Service, Testimonial

def home(request):
    content = SiteContent.objects.first()
    if content is None:
        content = SiteContent.objects.create()
    return render(request, "portfolio/home.html", {
        "content": content,
        "projects": Project.objects.all(),
        "skills": Skill.objects.all(),
        "services": Service.objects.all(),
        "testimonials": Testimonial.objects.all(),
    })
