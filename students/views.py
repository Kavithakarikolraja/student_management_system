from django.shortcuts import render
from django.shortcuts import redirect
from django.http import JsonResponse
from django.http import HttpResponse
import json
from django.views.decorators.csrf import csrf_exempt
from . forms import StudentForm
from django.db.models import Q,Count,Avg,Min,Max
from . models import Student,Department,Course,Skill
from django.test.utils import CaptureQueriesContext
from django.db import connection
from django.contrib.auth import login,logout
from django.contrib.auth.forms import UserCreationForm,AuthenticationForm
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import Group,User
from django.core.exceptions import PermissionDenied
from django.views import View
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import ListView,DetailView



# 1. Equivalent FBV and CBV (with Session Inspection)

# • visit_counter_fbv(request):
# 	1. Read "visits" from request.session.get("visits", 0) and add 1.
# 	2. Save the new count back into request.session["visits"].
# 	3. Return HttpResponse(f"FBV Visits: {visits}").
# • VisitCounterCBV(View):
# 	1. Define get(self, request) inside the class.
# 	2. Read "visits" from request.session.get("visits", 0), increment by 1, and update request.session["visits"].
# 	3. Return HttpResponse(f"CBV Visits: {visits}").
# 	4. In urls.py, wire it using VisitCounterCBV.as_view().

def visit_counter_fbv(request):
    visits = request.session.get("visits",0)+1
    request.session["visits"] = visits
    return HttpResponse(f"FBV visits : {visits}")

class visitCounterCBV(View):

    def get(self,request):
        visits = request.session.get("visits",0)+1
        request.session["visits"] = visits
        return HttpResponse(f"FBV visits : {visits}")
        

# • set_theme(request):
# 	1. Create a response object: response = HttpResponse("Theme saved") (or redirect(...)).
# 	2. Attach a non-sensitive cookie: response.set_cookie("theme", "dark", max_age=3600).
# 	3. Return response.
# • read_theme(request):
# 	1. Read the cookie using request.COOKIES.get("theme", "light").
# 	2. Return HttpResponse(f"Current theme: {theme}").


def set_theme(request):
    response = HttpResponse("Theme saved..!!")
    response.set_cookie("theme","dark",max_age=3600)
    return response

def read_theme(request):
    theme = request.COOKIES.get("theme","light")
    return HttpResponse(f"Current theme: {theme}")


# 3. Student List & Detail CBVs (with Login Protection)

# • StudentListView(LoginRequiredMixin, ListView):
# 	1. Inherit LoginRequiredMixin first (on the left) and ListView second.
# 	2. Set class attribute model = Student.
# 	3. Set template_name = "students/student_list.html" and context_object_name = "students".
# 	4. Optional: Set login_url = "/login/" if not configured globally in settings.py.
# • StudentDetailView(LoginRequiredMixin, DetailView):
# 	1. Inherit LoginRequiredMixin first and DetailView second.
# 	2. Set model = Student, template_name = "students/student_detail.html", and context_object_name = "student".
# 	3. In urls.py, use <int:pk>/ in the route path and .as_view() on the class.


class StudentListView(LoginRequiredMixin,ListView):
    model = Student
    template_name = "students/cbv_student_list.html"
    context_object_name = "students"
    login_url = "students:login"

class StudentDetailView(LoginRequiredMixin,DetailView):
    model = Student
    template_name = "students/cbv_student_detail.html"
    context_object_name = "student"
    login_url = "students:login"



#-----------------Authentication views-------------------------------

# 2. register_view(request):
# 	• Check if request.method == 'POST'.
# 	• If POST, instantiate UserCreationForm with request.POST. If form.is_valid(), save it into a user variable, call login(request, user), and redirect to your student list URL name.
# 	• If GET, instantiate an empty UserCreationForm.
# 	• Render 'register.html' passing {'form': form}.

def is_admin(user):
    if user.is_superuser or  user.groups.filter(name="Admin").exists():
        return True
    

def is_student(user):
    if user.groups.filter(name="Student").exists():
        return True



    
@login_required(login_url='students:login')
def admin_dashboard_view(request):

    if not is_admin(request.user):
        raise PermissionDenied
    return render(request,'students/admin_dashboard.html')


@login_required(login_url='students:login')
def student_dashboard_view(request):

    if not is_student(request.user):
        raise PermissionDenied
    return render(request,'students/student_dashboard.html')


def register_view(request):

    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            students_group,created = Group.objects.get_or_create(name="Student")
            user.groups.add(students_group)
            login(request,user)
            return redirect('students:page_list')
    else:
        form = UserCreationForm()

    return render(request,'students/register.html',{'form':form})

def login_view(request):

    if request.method == "POST":
        form = AuthenticationForm(request,data = request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request,user)
            if is_admin(user):
                return redirect('students:admin_dashboard')
            else:
                return redirect('students:student_dashboard')
    else:
        form = AuthenticationForm()
    return render(request,'students/login.html',{'form':form})

def logout_view(request):
    if request.method == "POST":
        logout(request)
    return redirect('students:login')





    
# Create your views here.

STUDENTS_DB = [
    {"id": 1, "name": "Arun Kumar", "email": "arun@example.com", "city": "Chennai"},
    {"id": 2, "name": "Priya Nair", "email": "priya@example.com", "city": "Coimbatore"},
]

@login_required(login_url='students:login')
def student_page_list(request):
    return render(request,"students/list.html",{"students":STUDENTS_DB})


@login_required(login_url='students:login')
def student_page_detail(request, student_id):
    for student in STUDENTS_DB:
        if student["id"] == student_id:
            return render(request, "students/detail.html", {"student": student})
    return HttpResponse("Student not found", status=404)

# 2. Upgrade student_list(request) (GET /api/students/):
# 	• Check if request.method != "GET": → return JsonResponse({"error": "Method not allowed"}, status=405).
# 	• Read the optional query parameter city = request.GET.get("city").
# 	• If city is provided, filter STUDENTS_DB where s["city"].lower() == city.lower(); otherwise keep all items in STUDENTS_DB.
# 	• Return JsonResponse({"count": len(results), "students": results}, status=200).

# again uppdgrading to perform ORM related operations


@login_required(login_url='students:login')
def student_list(request):

    query = request.GET.get("q"," ").strip()
    sort_by = request.GET.get("sort","-marks")

    allowed_sort = ["name","-name","marks","-marks","joined_at","-joined_at"]
    if sort_by not in allowed_sort:
        sort_by = "-marks"

    with CaptureQueriesContext(connection) as ctx:

        students = Student.objects.select_related("department","course").prefetch_related("skills")

        if sort_by:
            students = students.filter(
                Q(name__icontains=query)|
                Q(email__icontains = query)|
                Q(city__icontains= query)|
                Q(department__code__icontains = query)
            ).distinct()

        students = students.order_by(sort_by)

        overall_stats = students.aggregate(
            total_students=Count("id"),
            avg_marks=Avg("marks"),
            highest_marks=Max("marks"),
        )

        course_stats = Course.objects.annotate(
            student_count=Count("students"),
            avg_marks=Avg("students__marks"),
        ).order_by("-student_count", "code")

    print(f"[student_list] Total SQL Queries Executed: {len(ctx)}")
    context = {
         "students": students,
    "query": query,
    "sort_by": sort_by,
    "overall_stats": overall_stats,
    "course_stats": course_stats,
    }

    return render(request, "students/index.html", context)


    
# 4. Upgrade student_create(request) (POST /api/students/create/):
# 	• Add @csrf_exempt on the line right above def student_create(request):.
# 	• Check if request.method != "POST": → return JsonResponse({"error": "Method not allowed"}, status=405).
# 	• Parse request.body inside try: data = json.loads(request.body) and catch json.JSONDecodeError to return JsonResponse({"error": "Invalid JSON"}, status=400).
# 	• Extract and strip "name", "email", and "city" from data (str(data.get("name", "")).strip()). If any of the three is empty, return JsonResponse({"error": "name, email, and city are required"}, status=400).
# 	• Calculate new_id = STUDENTS_DB[-1]["id"] + 1 if STUDENTS_DB else 1, create the new_student dictionary, append() it to STUDENTS_DB, and return JsonResponse(new_student, status=201).

@csrf_exempt
@login_required(login_url='students:login')
def create_student(request):

    if request.method != "POST":
        return JsonResponse({
            "Error" : "Method not allowed"
        },status = 405)
    
    try:
        data = json.loads(request.body)
    except json.JSONDecodeError:
        return JsonResponse({
            "error": "Invalid JSON"
        }, status=400)
    name = str(data.get("name","").strip())
    email = str(data.get("email","").strip())
    city = str(data.get("city","").strip())

    if not name or not email or not city:
        return JsonResponse({
            "error" : "name,mail,city are required"
        },status = 404)

    new_id = STUDENTS_DB[-1]["id"] + 1 if STUDENTS_DB else 1
    new_student = {"id":new_id,"name":name,"email":email,"city":city}
    STUDENTS_DB.append(new_student)
    return JsonResponse(
        new_student,status = 201
    )
    


# 2. student_detail(request, student_id) — GET /api/students/<int:student_id>/

# • Method check: Reject non-GET with status=405.
# • Loop & search: Loop through for student in STUDENTS_DB::
# 	• if student["id"] == student_id: → return JsonResponse(student, status=200)
# • If the loop finishes without finding a match:
# 	• return JsonResponse({"error": "Student not found"}, status=404)



@login_required(login_url='students:login')
def student_detail(request,student_id):

   if request.method != "GET":
       return JsonResponse({
           "Error":"Method not allowed"
       },status=405)

   for student in STUDENTS_DB:
       if student["id"] == student_id:
           return JsonResponse({
               "student" : student
           },status=200)
       
   return JsonResponse({
        "Error" : "Student not found"
    },status = 404)

@login_required(login_url='students:login')
def student_by_department(request,dept_name):
    return JsonResponse({
        "route" :"by_departemnt",
        "department":dept_name
    })

@login_required(login_url='students:login')
def student_profile_slug(request,profile_slug):
    return JsonResponse({
        "route":"profile_slug",
        "slug":profile_slug
    })



# . students/views.py (Add student_register(request))

# • Imports at top: Import redirect alongside render (from django.shortcuts import render, redirect), and import StudentForm from .forms.
# • Logic inside student_register(request):
# 	• If request.method == "POST":
# 		• Bind form data: form = StudentForm(request.POST)
# 		• If form.is_valid():
# 			• Compute new_id (STUDENTS_DB[-1]["id"] + 1 if STUDENTS_DB else 1).
# 			• Append a dictionary with "id", "name", "email", and "city" (.strip()) from form.cleaned_data into STUDENTS_DB.
# 			• Return redirect("students:page_list").
# 	• Else (GET request):
# 		• Create an empty unbound form: form = StudentForm().
# 	• At the bottom (runs for both GET and invalid POST so errors display!): return render(request, "students/register.html", {"form": form}).

@login_required(login_url='students:login')
def student_register(request):

    if request.method == "POST":
        form = StudentForm(request.POST)
        if form.is_valid():
            new_id = STUDENTS_DB[-1]["id"]+1 if STUDENTS_DB else 1
            new_student = {"id":new_id,"name":form.cleaned_data["name"],"email":form.cleaned_data["email"],"city":form.cleaned_data["city"].strip()}
            STUDENTS_DB.append(new_student)
            return redirect("students:page_list")
    else:
        form =  StudentForm()

    return render(request,"students/student_form.html",{"form":form})


# • student_edit(request, student_id):
# 	1. Find the matching student dictionary in STUDENTS_DB by student_id (if not found, return HttpResponse("Student not found", status=404)).
# 	2. If request.method == "POST":
# 		• Bind form = StudentForm(request.POST, student_id=student_id).
# 		• If form.is_valid(): update student["name"], student["email"], and student["city"] (.strip()), then return redirect("students:page_detail", student_id=student_id).
# 	3. Else (GET):
# 		• Create form = StudentForm(initial=student, student_id=student_id).
# 	4. Return render(request, "students/edit.html", {"form": form, "student": student}).


@login_required(login_url='students:login')
def student_edit(request,student_id):

    student = next((s for s in STUDENTS_DB if s["id"] == student_id), None)
    if not student:
        return HttpResponse("Student not found!",status=404)

    if request.method == "POST":
        form = StudentForm(request.POST,student_id=student_id)
        if form.is_valid():
            student["name"] = form.cleaned_data["name"]
            student["email"] = form.cleaned_data["email"]
            student["city"] = form.cleaned_data["city"].strip()
            return redirect("students:page_detail",student_id=student_id)
    else:
        form = StudentForm(initial = student,student_id=student_id)

    return render(request,"students/edit.html",{"form":form,"student":student})


# • student_delete(request, student_id):
# 	1. Only allow POST: if request.method != "POST", return HttpResponse("Method not allowed", status=405).
# 	2. Loop with enumerate(STUDENTS_DB), find matching student_id, STUDENTS_DB.pop(i), break, and return redirect("students:page_list") (if not found, return 404).

@login_required(login_url='students:login')
def student_delete(request,student_id):
    if request.method != "POST":
        return HttpResponse("Method not allowed",status=405)
    student = next((s for s in STUDENTS_DB if s["id"] == student_id), None)
    if not student:
        return HttpResponse("Student not found!",status=404)
    for i,s in enumerate(STUDENTS_DB):
        if s["id"] == student_id:
            STUDENTS_DB.pop(i)
            break
    return redirect("students:page_list")






# 1. students/views.py — Create student_reports(request)

# • Import: Add Skill to your .models import line (Department, Course, Student, Skill).
# • Measure Queries: Wrap all ORM queries inside with CaptureQueriesContext(connection) as ctx: and print len(ctx) to the terminal so you verify zero N+1 leaks.
# • 5 ORM Queries Inside student_reports:
# 	1. overall_stats: Use Student.objects.aggregate(...) to compute total_students, avg_marks, highest_marks, and lowest_marks.
# 	2. dept_report: Annotate Department.objects with student_count (Count("students")) and avg_marks (Avg("students__marks")), ordered by "-avg_marks", "code".
# 	3. course_report: Annotate Course.objects with enrolled_count (Count("students")) and avg_marks (Avg("students__marks")), ordered by "-enrolled_count", "code".
# 	4. skill_report: Annotate Skill.objects with student_count (Count("students")), ordered by "-student_count", "name".
# 	5. top_students: Fetch the top 3 students (order_by("-marks", "name")[:3]) with "department", "course", and "profile" pre-joined via select_related(...). (Tip: wrap top_students in list(...) inside the with block so CaptureQueriesContext counts its SQL query too!)
# • Render: Pass all 5 variables + "query_count": len(ctx) into render(request, "students/reports.html", context).

@login_required(login_url='students:login')
def student_reports(request):
    with CaptureQueriesContext(connection) as ctx:

        overall_stats = Student.objects.aggregate(
            total_students = Count("name"),
            avg_marks = Avg("marks"),
            highest_marks = Max("marks"),
            lowest_marks = Min("marks"),
        )

        dept_report = Department.objects.annotate(
            student_count = Count("students"),
            avg_marks = Avg("students__marks")
        ).order_by("-avg_marks","code")

        course_report = Course.objects.annotate(
            enrolled_count = Count("students"),
            avg_marks = Avg("students__marks"),
        ).order_by("-enrolled_count","code")

        skill_report = Skill.objects.annotate(
            student_count = Count("students"),   
        ).order_by("-student_count","name")


        top_students = list(
            Student.objects.select_related("department","course","profile").order_by("-marks","name")[:3]
        )

        unassigned_students = list(
            Student.objects.filter(Q(department__isnull=True) | Q(course__isnull=True))
            .select_related("department", "course")
            .order_by("name")
        )


    print(f"Total Sql queries executed is: ",{len(ctx)})


    context = {
        "overall_stats":overall_stats,
        "dept_report":dept_report,
        "course_report":course_report,
        "skill_report":skill_report,
        "top_students":top_students,
        "unassigned_students":unassigned_students,
        "query_count":len(ctx),
    }

    return render(request,"students/report.html",context)
        