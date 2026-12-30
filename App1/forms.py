from django import forms
from .models import Student

class StudentForm(forms.ModelForm):

    class Meta:
        model = Student
        fields = ['name', 'rollno', 'course', 'department', 'photo']

    def clean_rollno(self):
        rollno = self.cleaned_data['rollno']

        if rollno <= 0:
            raise forms.ValidationError(
                "Roll number must be greater than zero"
            )

        return rollno