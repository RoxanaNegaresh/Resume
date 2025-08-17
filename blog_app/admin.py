from django.contrib import admin
from .models import Post,ImagePost,CommentPost

admin.sites.AdminSite.site_header = "پنل مدیریت سایت"
admin.sites.AdminSite.site_title = "پنل مدیریت سایت"
admin.sites.AdminSite.index_title = "پنل مدیریت"
# Register your models here.
admin.site.register(ImagePost)
admin.site.register(CommentPost)

@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ['title','writer','publish','status']
    ordering = ['-publish']
    list_filter = ['status','publish','writer']
    search_fields = ['title','description']
    list_editable = ['status']
    