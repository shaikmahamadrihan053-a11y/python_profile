from django.db import models

class SiteContent(models.Model):
    full_name = models.CharField(max_length=120, default="Your Name")
    professional_title = models.CharField(max_length=160, default="Senior Professional")
    availability = models.CharField(max_length=120, default="AVAILABLE FOR SELECT PROJECTS")
    hero_heading = models.CharField(max_length=220, default="I turn ideas into meaningful digital experiences.")
    hero_intro = models.TextField(default="I bring strategy, creativity, and technology together to build work that makes a difference.")
    about_heading = models.CharField(max_length=180, default="A little about me.")
    about_text = models.TextField(default="With 20 years of professional experience, I bring deep expertise, thoughtful problem-solving, and a track record of delivering meaningful results. I value clear communication, quality, and long-term relationships.")
    experience_years = models.CharField(max_length=30, default="20+")
    projects_count = models.CharField(max_length=30, default="25+")
    clients_count = models.CharField(max_length=30, default="15+")
    location = models.CharField(max_length=160, default="India")
    email = models.EmailField(default="hello@example.com")
    phone = models.CharField(max_length=50, default="+91 98765 43210")
    linkedin_url = models.URLField(blank=True)
    github_url = models.URLField(blank=True)
    instagram_url = models.URLField(blank=True)
    footer_text = models.CharField(max_length=220, default="Thoughtful work. Meaningful impact.")
    def __str__(self):
        return "Main portfolio content"
    class Meta:
        verbose_name = "Site content"
        verbose_name_plural = "Site content"

class Project(models.Model):
    title = models.CharField(max_length=160)
    category = models.CharField(max_length=100, default="Featured project")
    description = models.TextField(blank=True)
    image = models.ImageField(upload_to="projects/", blank=True, null=True)
    project_url = models.URLField(blank=True)
    display_order = models.PositiveIntegerField(default=0)
    featured = models.BooleanField(default=True)
    class Meta:
        ordering = ["display_order", "-id"]
    def __str__(self):
        return self.title

class Skill(models.Model):
    name = models.CharField(max_length=100)
    group = models.CharField(max_length=100, default="Core skills")
    level = models.CharField(max_length=60, blank=True, default="Proficient")
    display_order = models.PositiveIntegerField(default=0)
    class Meta:
        ordering = ["display_order", "name"]
    def __str__(self):
        return self.name

class Service(models.Model):
    title = models.CharField(max_length=140)
    description = models.TextField()
    display_order = models.PositiveIntegerField(default=0)
    class Meta:
        ordering = ["display_order", "title"]
    def __str__(self):
        return self.title

class Testimonial(models.Model):
    client_name = models.CharField(max_length=120)
    role = models.CharField(max_length=140, blank=True)
    quote = models.TextField()
    display_order = models.PositiveIntegerField(default=0)
    class Meta:
        ordering = ["display_order", "-id"]
    def __str__(self):
        return self.client_name
