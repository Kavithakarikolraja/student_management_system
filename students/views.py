from django.shortcuts import render
from django.http import JsonResponse

# Create your views here.

def student_list(request):
    city = request.GET.get("city","All")
    return JsonResponse({
        "route" : "students",
        "filtered_city" : city
    })

def create_student(request):
    return JsonResponse({
        "route" : "studnet_create",
        "method" : request.method 
    })



# 	• student_detail(request, student_id): Return JsonResponse({"route": "student_detail", "id": student_id, "type": type(student_id).__name__}).
# 	• student_by_department(request, dept_name): Return JsonResponse({"route": "by_department", "department": dept_name}).
#   • student_profile_slug(request, profile_slug): Return JsonResponse({"route": "profile_slug", "slug": profile_slug}).


def student_detail(request,student_id):
    return JsonResponse({
        "route" : "student_detail",
        "id" : student_id,
        "type" : type(student_id).__name__

    })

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