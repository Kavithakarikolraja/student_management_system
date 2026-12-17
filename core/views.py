from django.shortcuts import render
from django.http import HttpResponse,JsonResponse

def healthCheck(request):
    return JsonResponse(
        {"status":"live",
         "day":1}
        )

# Create your views here.
