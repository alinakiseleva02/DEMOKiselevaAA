from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.core.validators import RegexValidator
from .models import Request, UserWithPhone

login_validator = RegexValidator(
    r'^[a-zA-Z0-9]+$', 
    'Логин должен содержать только латинские буквы и цифры.'
)

class CustomUserCreationForm(UserCreationForm):
    username = forms.CharField(
        label="Логин", 
        validators=[login_validator]
    )
    
    class Meta(UserCreationForm.Meta):
        model = UserWithPhone
        fields = ('username', 'first_name', 'last_name', 'birth_date', 'phone', 'email')
        widgets = {
            'birth_date': forms.DateInput(format='%d.%m.%Y', attrs={'placeholder': 'ДД.ММ.ГГГГ'}), 
        }

    def clean_username(self):
        username = self.cleaned_data.get('username')
        if len(username) < 6:
            raise forms.ValidationError("Логин должен быть длиной минимум 6 символов.")
        return username

class RequestForm(forms.ModelForm):
    class Meta:
        model = Request
        fields = ['service', 'start_date', 'payment_method']
        widgets = {
            'start_date': forms.DateInput(format='%d.%m.%Y', attrs={'placeholder': 'ДД.ММ.ГГГГ'}),
        }