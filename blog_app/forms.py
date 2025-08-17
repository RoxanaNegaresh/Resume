from django import forms
from .models import CommentPost


class Comment(forms.Form):
    name = forms.CharField(max_length=50,min_length=5,label='Name',required=False)
    text = forms.CharField(widget=forms.Textarea,label='description')




# در فایل forms.py

class ContactForm(forms.Form):
    name = forms.CharField(max_length=100)
    email = forms.EmailField()
    subject = forms.CharField(max_length=100)
    message = forms.CharField(widget=forms.Textarea)