from django.http import JsonResponse

def user_service(request):
    return JsonResponse({"service": "Asok User Service", "status": "running"})