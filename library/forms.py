from .models import *
from django import forms


class BookForm(forms.ModelForm):
    class Meta:
        model = Book
        fields = "__all__"


class AoutherForm(forms.ModelForm):
    class Meta:
        model = Aouther
        fields = "__all__"


class AoutherBookForm(forms.ModelForm):
    class Meta:
        model = AoutherBook
        fields = "__all__"


class MemberForm(forms.ModelForm):
    class Meta:
        model = Member
        fields = "__all__"

        widgets={
            'birthday':forms.DateInput(
            attrs={
                'type': 'date',
                'class': 'form-control',
                'placeholder': 'age'
            }
        )
        }


class CustomerForm(forms.ModelForm):
    class Meta:
        model = Customer
        fields = "__all__"


class ManagerForm(forms.ModelForm):
    class Meta:
        model = Manager
        fields = "__all__"
