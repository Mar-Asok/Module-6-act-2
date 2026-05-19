from django.http import JsonResponse

def product_service(request):
    return JsonResponse({"service": "Asok Product Service", "status": "running"})