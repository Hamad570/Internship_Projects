from django.http import JsonResponse
import datetime

def hello(request):
    return JsonResponse({"message": "Hello, World!"})

def status(request):
    return JsonResponse({
        "status": "ok",
        "time": datetime.datetime.now().isoformat()
    })