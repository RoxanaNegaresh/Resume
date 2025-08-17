from django.urls import path
from .views import *
from blog_app import views

app_name = "blog"
urlpatterns = [
    
    path("posts/", index, name="posts"),
    path("post/<int:id>", view=post_details, name="post_d"),
    path('go_back/', views.go_back, name='go_back'),  # این خط را اضافه کنید

]
