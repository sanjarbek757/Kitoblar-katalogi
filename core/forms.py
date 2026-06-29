from django import forms

class StudentForm(forms.Form):
    username = forms.CharField(max_length=50, min_length=4)
    password = forms.CharField(widget=forms.PasswordInput())
    email = forms.EmailField()
    bio = forms.CharField(widget=forms.Textarea)

class BookForm(forms.Form):
    title = forms.CharField(max_length=100)
    author = forms.CharField(max_length=100)
    year = forms.IntegerField()
    genre = forms.CharField(max_length=100)