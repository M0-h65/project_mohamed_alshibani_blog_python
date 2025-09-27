from django import forms

class CommentForm(forms.Form):
    name = forms.CharField(max_length=100, label='الاسم')
    email = forms.EmailField(label='البريد الإلكتروني')
    comment = forms.CharField(widget=forms.Textarea, label='التعليق')


