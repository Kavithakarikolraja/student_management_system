from django.shortcuts import render
from django.shortcuts import redirect
from django.http import JsonResponse
from django.http import HttpResponse
import json
from django.views.decorators.csrf import csrf_exempt
from . forms import StudentForm
from django.db.models import Q,Count,Avg,Min,Max
from . models import Student,Department,Course
from django.test.utils import CaptureQueriesContext
from django.db import connection

# Create your views here.

STUDENTS_DB = [
    {"id": 1, "name": "Arun Kumar", "email": "arun@example.com", "city": "Chennai"},
    {"id": 2, "name": "Priya Nair", "email": "priya@example.com", "city": "Coimbatore"},
]

def student_page_list(request):
    return render(request,"students/list.html",{"students":STUDENTS_DB})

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


def student_by_departement(request,dept_name):
    return JsonResponse({
        "route" :"by_departemnt",
        "department":dept_name
    })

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

    return render(request,"students/register.html",{"form":form})


# • student_edit(request, student_id):
# 	1. Find the matching student dictionary in STUDENTS_DB by student_id (if not found, return HttpResponse("Student not found", status=404)).
# 	2. If request.method == "POST":
# 		• Bind form = StudentForm(request.POST, student_id=student_id).
# 		• If form.is_valid(): update student["name"], student["email"], and student["city"] (.strip()), then return redirect("students:page_detail", student_id=student_id).
# 	3. Else (GET):
# 		• Create form = StudentForm(initial=student, student_id=student_id).
# 	4. Return render(request, "students/edit.html", {"form": form, "student": student}).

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