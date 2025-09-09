from django.db import models

class Record(models.Model):
	GENDER_CHOICES = [
		('Male', 'Male'),
		('Female', 'Female'),
	]

	SECTION_CHOICES = [
		("A1", "A1"),
		("B1", "B1"),
		("C1", "C1"),
		("C2", "C2"),
		("C3", "C3"),
		("D1", "D1"),
		("E1", "E1"),
		("E2", "E2"),
	]

	COURSE_CHOICES = [
		("Bachelor of Science in Civil Engineering", "Bachelor of Science in Civil Engineering"),
		("Bachelor of Science in Computer Science", "Bachelor of Science in Computer Science"),
		("Bachelor of Science in Information System", "Bachelor of Science in Information System"),
		("Bachelor of Science in Hotel and Restaurant Management", "Bachelor of Science in Hotel and Restaurant Management"),
		("Bachelor of Science in Accountancy", "Bachelor of Science in Accountancy"),
		("Bachelor of Science in Business Administration", "Bachelor of Science in Business Administration"),
		("Bachelor of Arts in Communication", "Bachelor of Arts in Communication"),
		("Bachelor of Arts in Literature", "Bachelor of Arts in Literature"),
		("Bachelor of Arts in Business Management", "Bachelor of Arts in Business Management"),
		("Bachelor of Arts in Entrepreneurship", "Bachelor of Arts in Entrepreneurship"),
	]

	SEMESTER_CHOICES = [
		("First Semester", "First Semester"),
		("Second Semester", "Second Semester"),
	]

	GRADE_CHOICES = [
		("First Year", "First Year"),
		("Second Year", "Second Year"),
		("Third Year", "Third Year"),
		("Fourth Year", "Fourth Year"),
	]

	registered = models.DateTimeField(auto_now_add=True)
	photo = models.ImageField(upload_to='student-img/', blank=True, null=True)
	first_name = models.CharField(max_length=50)
	last_name = models.CharField(max_length=50)
	email = models.EmailField(max_length=100)
	phone = models.CharField(max_length=15)
	address = models.CharField(max_length=100)
	course = models.CharField(max_length=100, choices=COURSE_CHOICES)
	birthday = models.DateField()
	gender = models.CharField(max_length=20, choices=GENDER_CHOICES)
	section = models.CharField(max_length=10, choices=SECTION_CHOICES)
	semester = models.CharField(max_length=20, choices=SEMESTER_CHOICES)
	grade = models.CharField(max_length=20, choices=GRADE_CHOICES)
	guardian_name = models.CharField(max_length=50)
	guardian_phone = models.CharField(max_length=15)

	def __str__(self):
		return f"{self.first_name} {self.last_name}"