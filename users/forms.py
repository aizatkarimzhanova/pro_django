from django import forms
from users.models import CustomUser
from django.contrib.auth.forms import UserCreationForm

GENDER = (
    ('MALE', 'MALE'),
    ('FEMALE', 'FEMALE')
)

class CustomUserForm(UserCreationForm):
    email = forms.EmailField(required=True)
    photo = forms.ImageField(required=True)
    phone_number = forms.CharField(max_length=15, initial='+996', required=True)
    gender = forms.ChoiceField(choices=GENDER, required=True)
    city = forms.CharField(max_length=100, required=True)

    class Meta(UserCreationForm.Meta):
        model = CustomUser
        # Указываем только те поля, которые должны отображаться в форме.
        # password1 и password2 добавятся автоматически от UserCreationForm.
        fields = (
            'username',
            'first_name',
            'last_name',
            'email',
            'photo',
            'phone_number',
            'gender',
            'city',
        )

    def save(self, commit=True):
        user = super().save(commit=False)
        # Явно присваиваем значения из формы полям модели
        user.email = self.cleaned_data['email']
        user.photo = self.cleaned_data['photo']
        user.phone_number = self.cleaned_data['phone_number']
        user.gender = self.cleaned_data['gender']
        user.city = self.cleaned_data['city']
        
        if commit:
            user.save()
        return user