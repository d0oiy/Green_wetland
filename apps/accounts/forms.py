from django import forms
from django.contrib.auth import get_user_model
from django.contrib.auth.forms import UserCreationForm
from .models import StudentProfile

User = get_user_model()

class StudentRegistrationForm(UserCreationForm):
    full_name = forms.CharField(
        label='Nama Lengkap',
        max_length=150,
        required=True,
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Contoh: Ahmad Rizki Pratama'})
    )
    email = forms.EmailField(
        label='Alamat Email',
        required=True,
        widget=forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'email@sekolah.sch.id'})
    )
    school_name = forms.CharField(
        label='Asal Sekolah',
        max_length=150,
        required=False,
        initial='SMP Negeri di Indonesia',
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Contoh: SMPN 1 Banjarmasin'})
    )
    grade_level = forms.ChoiceField(
        label='Tingkat Kelas',
        choices=User.GRADE_CHOICES,
        widget=forms.Select(attrs={'class': 'form-select'})
    )
    avatar_preset = forms.ChoiceField(
        label='Pilih Avatar Karakter',
        choices=User.AVATAR_PRESETS,
        widget=forms.Select(attrs={'class': 'form-select'})
    )

    class Meta(UserCreationForm.Meta):
        model = User
        fields = ('username', 'full_name', 'email', 'school_name', 'grade_level', 'avatar_preset')

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['username'].widget.attrs.update({'class': 'form-control', 'placeholder': 'Nama pengguna unik (tanpa spasi)'})
        self.fields['password1'].widget.attrs.update({'class': 'form-control', 'placeholder': 'Minimal 6 karakter'})
        self.fields['password2'].widget.attrs.update({'class': 'form-control', 'placeholder': 'Ulangi kata sandi'})


class StudentProfileUpdateForm(forms.ModelForm):
    full_name = forms.CharField(
        label='Nama Lengkap',
        max_length=150,
        widget=forms.TextInput(attrs={'class': 'form-control'})
    )
    school_name = forms.CharField(
        label='Asal Sekolah',
        max_length=150,
        required=False,
        widget=forms.TextInput(attrs={'class': 'form-control'})
    )
    grade_level = forms.ChoiceField(
        label='Tingkat Kelas',
        choices=User.GRADE_CHOICES,
        widget=forms.Select(attrs={'class': 'form-select'})
    )
    avatar_preset = forms.ChoiceField(
        label='Avatar Karakter',
        choices=User.AVATAR_PRESETS,
        widget=forms.Select(attrs={'class': 'form-select'})
    )
    bio = forms.CharField(
        label='Motto / Bio Penjelajah',
        required=False,
        widget=forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Tuliskan motomu dalam menjaga kelestarian lingkungan...'})
    )
    city = forms.CharField(
        label='Kota / Daerah Asal',
        max_length=100,
        required=False,
        widget=forms.TextInput(attrs={'class': 'form-control'})
    )
    favorite_wetland_type = forms.CharField(
        label='Ekosistem Lahan Basah Favorit',
        max_length=100,
        required=False,
        widget=forms.TextInput(attrs={'class': 'form-control'})
    )

    class Meta:
        model = User
        fields = ('full_name', 'school_name', 'grade_level', 'avatar_preset', 'bio')

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if hasattr(self.instance, 'student_profile'):
            self.fields['city'].initial = self.instance.student_profile.city
            self.fields['favorite_wetland_type'].initial = self.instance.student_profile.favorite_wetland_type

    def save(self, commit=True):
        user = super().save(commit=commit)
        if commit:
            profile, _ = StudentProfile.objects.get_or_create(user=user)
            profile.city = self.cleaned_data.get('city', profile.city)
            profile.favorite_wetland_type = self.cleaned_data.get('favorite_wetland_type', profile.favorite_wetland_type)
            profile.save()
        return user
