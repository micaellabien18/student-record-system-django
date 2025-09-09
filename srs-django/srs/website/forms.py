from django import forms
from .models import Record

class AddRecordForm(forms.ModelForm):
	photo = forms.ImageField(
		required=True, 
		widget=forms.ClearableFileInput(attrs={'class': 'form-control', 'id': 'customFile', 'accept': 'image/*'})
	)

	first_name = forms.CharField(
		required=True, 
		widget=forms.TextInput(attrs={"class": "form-control"}), 
		label="First Name"
	)

	last_name = forms.CharField(
		required=True, 
		widget=forms.TextInput(attrs={"class": "form-control"}), 
		label="Last Name"
	)

	email = forms.EmailField(
		required=True, 
		widget=forms.EmailInput(attrs={"class": "form-control"}), 
		label="Email"
	)

	address = forms.CharField(
		required=True, 
		widget=forms.TextInput(attrs={"class": "form-control"}), 
		label="Address"
	)

	phone = forms.CharField(
		required=True, 
		widget=forms.TextInput(attrs={ 
			"class": "form-control", 
			"type": "tel", 
			"pattern": "[0-9]+"}), 
		label="Phone"
	)

	gender = forms.ChoiceField(
		required=True,
		choices=[("", ""), ("Male", "Male"), ("Female", "Female")],
		widget=forms.Select(attrs={"class": "form-control"}),
		label="Gender"
	)

	birthday = forms.DateField(
		required=True, 
		widget=forms.DateInput(attrs={"class": "form-control", "type": "date"}), 
		label="Birthday"
	)

	course = forms.ChoiceField(
		required=True,
		choices=[("", ""),("Bachelor of Science in Civil Engineering", "Bachelor of Science in Civil Engineering"),
		("Bachelor of Science in Computer Science", "Bachelor of Science in Computer Science"),
		("Bachelor of Science in Information System", "Bachelor of Science in Information System"),
		("Bachelor of Science in Hotel and Restaurant Management", "Bachelor of Science in Hotel and Restaurant Management"),
		("Bachelor of Science in Accountancy", "Bachelor of Science in Accountancy"),
		("Bachelor of Science in Business Administration", "Bachelor of Science in Business Administration"),
		("Bachelor of Arts in Communication", "Bachelor of Arts in Communication"),
		("Bachelor of Arts in Literature", "Bachelor of Arts in Literature"),
		("Bachelor of Arts in Business Management", "Bachelor of Arts in Business Management"),
		("Bachelor of Arts in Entrepreneurship", "Bachelor of Arts in Entrepreneurship")],
		widget=forms.Select(attrs={"class": "form-control"}),
		label="Course"
	)

	section = forms.ChoiceField(
		required=True,
		choices=[("", ""), ("A1", "A1"), ("B1", "B1"), ("C1", "C1"),
			("C2", "C2"), ("C3", "C3"), ("D1", "D1"), ("E1", "E1"), ("E2", "E2")],
		widget=forms.Select(attrs={"class": "form-control"}),
		label="Section"
	)

	semester = forms.ChoiceField(
		required=True,
		choices=[("", ""), ("First Semester", "First Semester"),
			("Second Semester", "Second Semester")],
		widget=forms.Select(attrs={"class": "form-control"}),
		label="Semester"
	)
   
	grade = forms.ChoiceField(
		required=True,
		choices=[("", ""), ("First Year", "First Year"),
			("Second Year", "Second Year"),
			("Third Year", "Third Year"),
			("Fourth Year", "Fourth Year")],
		widget=forms.Select(attrs={"class": "form-control"}),
		label="Grade Level"
	)

	guardian_name = forms.CharField(
		required=True, 
		widget=forms.TextInput(attrs={"class": "form-control"}), 
		label="Guardian's Name"
	)

	guardian_phone = forms.CharField(
		required=True, 
		widget=forms.TextInput(attrs={"class": "form-control", 
			"type": "tel", 
			"pattern": "[0-9]+"}), 
		label="Guardian's Phone"
	)

	class Meta:
		model = Record
		exclude = ("user",)