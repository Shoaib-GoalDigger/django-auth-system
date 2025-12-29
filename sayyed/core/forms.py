from django import forms
from django.contrib.auth.models import User

# collect the data from User
class SignupForm(forms.Form):
    username = forms.CharField(label='username', max_length=150)
    email = forms.EmailField(label='email')
    password = forms.CharField(label='password', widget=forms.PasswordInput)
    confirm_password = forms.CharField(label='confirm_password', widget=forms.PasswordInput)
    
    # method and feild and will validate it here
    def clean_username(self):
        username = self.cleaned_data.get('username')
        if User.objects.filter(username=username).exists():
            raise forms.ValidationError('username Already exists!!')
        return username
    
# it will validate our passwords and also validate the clean_username one more time for security purpose 
    def clean(self):
        cleaned_data = super().clean()
        password = cleaned_data.get('password')
        confirm_password = cleaned_data.get('confirm_password')
        
        if password and confirm_password and password != confirm_password:
            raise forms.ValidationError('Password already Exits !!')
        
    