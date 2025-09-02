from django import forms
from .models import Student, Parent

class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        # Remove 'zip_code' completely
        fields = [f.name for f in Student._meta.fields if f.name != 'zip_code']
        widgets = {
            'address': forms.Textarea(attrs={'rows': 3}),
            'year_of_entry': forms.NumberInput(attrs={'min': 2000, 'max': 2030}),
        }

    photo = forms.ImageField(required=False, widget=forms.ClearableFileInput)

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        # Set default stream choices
        self.fields['stream'].choices = [
            ('blue', 'Blue'), 
            ('green', 'Green'), 
            ('yellow', 'Yellow'), 
            ('red', 'Red'), 
            ('orange', 'Orange')
        ]

        # Adjust streams based on current_class
        if self.instance and self.instance.current_class:
            cls = self.instance.current_class
            if cls in ['S1','S2','S3','S4']:
                self.fields['stream'].choices = [
                    ('blue','Blue'), ('green','Green'), ('yellow','Yellow'),
                    ('red','Red'), ('orange','Orange')
                ]
            elif cls in ['S5','S6']:
                self.fields['stream'].choices = [
                    ('blue','Blue'), ('red','Red'), ('orange','Orange')
                ]

class ParentForm(forms.ModelForm):
    class Meta:
        model = Parent
        fields = '__all__'
        widgets = {
            'address': forms.Textarea(attrs={'rows': 3}),
        }

    photo = forms.ImageField(required=False, widget=forms.ClearableFileInput)
