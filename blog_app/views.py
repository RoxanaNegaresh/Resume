from django.shortcuts import redirect, render, HttpResponse
from .models import Post, CommentPost
from django.core.paginator import Paginator, InvalidPage
from .forms import Comment
from django.urls import reverse
from django.core.mail import EmailMessage
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .forms import ContactForm




# Create your views here.


# def comment(request, id):
#     print(request.method)
#     if request.method == "POST":
#         form = Comment(request.POST)
#         if form.is_valid():
#             post = Post.objects.get(id=id)
#             c_f = form.cleaned_data
#             comment = CommentPost.objects.create(
#                 comment_post=post, name=c_f.get("name"), comment_text=c_f.get("text")
#             )
#             print(c_f)
#     else:
#         form = Comment()
#     return redirect(f"{request.get_host()}/blog/{id}")
# ----------------------------------------------------------------------------------------------
# IN METHOD BE FUNCTION post_details MONTAGHEL SHOD


def Resume(request):
    posts = Post.objects.filter(status=Post.Status.PUBLISH).prefetch_related('images')
    return render(request, 'blog/Resume.html', {'posts': posts})

def index(request):
    posts = Post.objects.all()
    paginator = Paginator(posts, 2)
    page = request.GET.get("page", 1)
    try:
        result = paginator.page(page)
        print(paginator.num_pages)
    except InvalidPage:
        result = paginator.page(1)

    return render(
        request=request,
        template_name="blog/index.html",
        context={"posts": posts, "result": result},
    )


def post_details(request, id):
    if request.method == "POST":
        form = Comment(request.POST)
        if form.is_valid():
            post = Post.objects.get(id=id)
            c_f = form.cleaned_data
            comment = CommentPost.objects.create(
                comment_post=post,
                name=c_f.get("name"),
                comment_text=c_f.get("text"),
                comment_status=True  # Change to True if you want to auto-publish comments
            )
    else:
        form = Comment()
    post = Post.objects.get(id=id)
    comment = post.comment.filter(comment_status=True)
    return render(
        request=request,
        template_name="blog/detail.html",
        context={"post": post, "comment": comment, "form": form},
    )
    
    
def go_back(request):
    return redirect(reverse('Resume'))




@csrf_exempt
def send_email(request):
    receiving_email_address = 'roxananegaresh@gmail.com'  # Replace with your receiving email address
    
    if request.method == 'POST':
        name = request.POST.get('name', '')
        email = request.POST.get('email', '')
        subject = request.POST.get('subject', '')
        message = request.POST.get('message', '')

        # Create EmailMessage object
        email_message = EmailMessage()
        email_message.subject = subject
        email_message.body = f'From: {name}\nEmail: {email}\n\nMessage:\n{message}'
        email_message.to = [receiving_email_address]
        email_message.reply_to = [email]

        try:
            email_message.send()
            return JsonResponse({'status': 'success'})
        except Exception as e:
            return JsonResponse({'status': 'error', 'error_message': str(e)})
    
    return JsonResponse({'status': 'error', 'error_message': 'Invalid request method'})




def contact_view(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            # پردازش و ارسال ایمیل
            # (نحوه ارسال ایمیل را می‌توانید مطابق با قسمت‌های قبلی مشاهده کنید)
            return JsonResponse({'status': 'success'})  # یا هر نتیجه‌ای که تصمیم بگیرید
    else:
        form = ContactForm()
    
    return render(request, 'your_template.html', {'form': form})

