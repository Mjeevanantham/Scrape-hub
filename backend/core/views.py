from django.http import JsonResponse
from django.views.decorators.http import require_http_methods

@require_http_methods(["GET"])
def health_check(request):
    """
    Health check endpoint that returns server status.
    
    Returns:
        JSOM response with status and message
    """
    return JsonResponse({
        'status': 'healthy',
        'message': 'Server is running',
        'code': 200
    })