
# 1. students/forms.py (New File)

# • Imports: Import forms from django, and import STUDENTS_DB from .views (Tip: put from .views import STUDENTS_DB inside clean_email() if Python raises a circular import error!).
# • Class: Define class StudentForm(forms.Form): with 3 class attributes:
# 	1. name: forms.CharField(min_length=3, max_length=50)
# 	2. email: forms.EmailField()
# 	3. city: forms.CharField(min_length=2, max_length=50)
# • Custom Validation Methods:
# 	1. clean_email(self): Read self.cleaned_data["email"].lower().strip(), loop through STUDENTS_DB to check if any student already has that email (case-insensitive), raise forms.ValidationError("This email is already registered.") if found, and return email at the end.
# 	2. clean_name(self): Read self.cleaned_data["name"].strip(), raise forms.ValidationError("Name cannot be only numbers.") if name.isdigit(), and return name at the end.


from django import forms


class StudentForm(forms.Form):
    name = forms.CharField(min_length=3,max_length=50)
    email = forms.EmailField()
    city = forms.CharField(min_length=2,max_length=50)

    def __init__(self,*args,student_id=None,**kwargs):
        self.student_id = student_id
        super().__init__(*args,**kwargs)

    

    def clean_email(self):
        from . views import STUDENTS_DB
        email = self.cleaned_data["email"].lower().strip()
        for s in STUDENTS_DB:
            if s["email"] == email and s["id"] != self.student_id:
                forms.ValidationError("Email already registered..!!!")
        return email

    def clean_name(self):
        name = self.cleaned_data["name"].strip()

        if name.isdigit():
            forms.ValidationError("Name cannot be only numbers.")
        return name
