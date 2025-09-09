from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from .forms import AddRecordForm
from .models import Record
from django.db.models import Count
from django.views import View
from django.http import HttpResponse
from reportlab.pdfgen import canvas
from django.template.loader import get_template
from django.template import Context
from xhtml2pdf import pisa
from django.template.loader import render_to_string

class pdf(View):
    template_name = 'pdf.html'

    def get(self, request, student_id):
        if request.user.is_authenticated:
            student_record = Record.objects.get(id=student_id)

            html_content = render_to_string(self.template_name, {'student_record': student_record})

            response = HttpResponse(content_type='application/pdf')
            filename = f"{student_record.first_name}_{student_record.last_name}_Record.pdf"
            response['Content-Disposition'] = f'inline; filename="{filename}"'

            pisa_status = pisa.CreatePDF(html_content, dest=response)

            if pisa_status.err:
                return HttpResponse('We had some errors with code %s <pre>%s</pre>' % (pisa_status.err, html_content))

            return response
        else:
            return redirect('signin')

def dashboard(request):
	if request.user.is_authenticated:
		female_student_count = Record.objects.filter(gender='Female').count()
		male_student_count = Record.objects.filter(gender='Male').count()
		all_student_count = Record.objects.all().count()

		course_mapping = {
			"Bachelor of Science in Civil Engineering": "BSCE",
			"Bachelor of Science in Computer Science": "BSCS",
			"Bachelor of Science in Information System": "BSIS",
			"Bachelor of Science in Hotel and Restaurant Management": "BSHRM",
			"Bachelor of Science in Accountancy": "BSA",
			"Bachelor of Science in Business Administration": "BSBA",
			"Bachelor of Arts in Communication": "BAC",
			"Bachelor of Arts in Literature": "BAL",
			"Bachelor of Arts in Business Management": "BABM",
			"Bachelor of Arts in Entrepreneurship": "BAE",
		}

		course_counts = {}

		for course, short_name in course_mapping.items():
			course_counts[short_name] = Record.objects.filter(course=course).count()

		grade_level_mapping = {
			"First Year": "1st Year",
			"Second Year": "2nd Year",
			"Third Year": "3rd Year",
			"Fourth Year": "4th Year",
		}

		year_level_counts = {}

		for grade_level, short_name in grade_level_mapping.items():
			year_level_counts[short_name] = Record.objects.filter(grade=grade_level).count()

		return render(request, 'dashboard.html', {
			'female_student_count': female_student_count,
			'male_student_count': male_student_count,
			'all_student_count': all_student_count,
			'course_counts': course_counts,
			'year_level_counts': year_level_counts,
		})
	else:
		messages.success(request, "Unauthorized access. Please log in to view this page.")
		return redirect('signin')


def signin(request):
	if request.method == 'POST':
		username = request.POST['username']
		password = request.POST['password']
		user = authenticate(request, username=username, password=password)

		if user is not None:
			login(request, user)
			messages.success(request, "You have been logged in successfully.")
			return redirect('dashboard')
		else:
			messages.success(request, "Unauthorized access. Please log in to view this page.")
			return redirect('signin')
	else:
		return render(request, 'signin.html')

def students(request):
	if request.user.is_authenticated:
			records = Record.objects.all()
			return render(request, 'students.html', {'records': records})
	else:
		messages.success(request, "Unauthorized access. Please log in to view this page.")
		return redirect('signin')

def logout_user(request):
	logout(request)
	messages.success(request, "You've been logged out successfully.")
	return redirect('signin')

def add(request):
   if request.user.is_authenticated:
      if request.method == "POST":
         form = AddRecordForm(request.POST, request.FILES)
         if form.is_valid():
            add = form.save()
            messages.success(request, "Student record added successfully.")
            return redirect('students')
         else:
            print(form.errors)
      else:
         form = AddRecordForm()
      return render(request, 'add.html', {'form': form})
   else:
      messages.success(request, "Unauthorized access. Please log in to view this page.")
      return redirect('signin')

def student_record(request, pk):
	if request.user.is_authenticated:
		student_record = Record.objects.get(id=pk)
		return render(request, 'record.html', {'student_record':student_record})
	else:
		messages.success(request, "Unauthorized access. Please log in to view this page.")
		return redirect('signin')


def update(request, pk):
    if request.user.is_authenticated:
        current_record = Record.objects.get(id=pk)
        form = AddRecordForm(request.POST or None, request.FILES or None, instance=current_record)
        if form.is_valid():
            form.save()
            messages.success(request, "Changes saved successfully. The record has been updated.")
            return redirect('record', pk=current_record.pk)
        return render(request, 'update.html', {'form': form})
    else:
        messages.success(request, "Unauthorized access. Please log in to view this page.")
        return redirect('signin')

def delete(request, pk):
	if request.user.is_authenticated:
		delete_it = Record.objects.get(id=pk)
		delete_it.delete()
		messages.success(request, "The record has been successfully removed.")
		return redirect('students')
	else:
		messages.success(request, "Unauthorized access. Please log in to view this page.")
		return redirect('signin')

class QRCodePageView(View):
    qrcode = 'qrcode.html'

    def get(self, request, *args, **kwargs):
        if request.user.is_authenticated:
            student_id = kwargs.get('student_id')
            student_record = Record.objects.get(id=student_id)
            return render(request, self.qrcode, {'student_id': student_id, 'student_record': student_record})
        else:
            messages.success(request, "Unauthorized access. Please log in to view this page.")
            return redirect('signin')