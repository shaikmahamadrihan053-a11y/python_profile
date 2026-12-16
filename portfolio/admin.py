from django.contrib import admin
from .models import SiteContent, Project, Skill, Service, Testimonial

@admin.register(SiteContent)
class SiteContentAdmin(admin.ModelAdmin):
    fieldsets = (
        ("Profile", {"fields": ("full_name", "professional_title", "availability")}),
        ("Homepage", {"fields": ("hero_heading", "hero_intro")}),
        ("About & statistics", {"fields": ("about_heading", "about_text", "experience_years", "projects_count", "clients_count")}),
        ("Contact & social links", {"fields": ("location", "email", "phone", "linkedin_url", "github_url", "instagram_url")}),
        ("Footer", {"fields": ("footer_text",)}),
    )
    def has_add_permission(self, request):
        return not SiteContent.objects.exists()

@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ("title", "category", "featured", "display_order")
    list_filter = ("category", "featured")
    search_fields = ("title", "description")
    list_editable = ("featured", "display_order")

@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ("name", "group", "level", "display_order")
    list_filter = ("group",)
    list_editable = ("level", "display_order")

@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ("title", "display_order")
    list_editable = ("display_order",)

@admin.register(Testimonial)
class TestimonialAdmin(admin.ModelAdmin):
    list_display = ("client_name", "role", "display_order")
    list_editable = ("display_order",)
