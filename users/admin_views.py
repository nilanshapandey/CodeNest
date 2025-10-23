from django.views.decorators.csrf import csrf_exempt
from django.http import JsonResponse
from .utils import generate_ai_response
import json

@csrf_exempt
def generate_admin_ai(request):
    if request.method == 'POST':
        try:
            body = json.loads(request.body)
            msg = body.get('message')
            if msg:
                reply = generate_ai_response(msg)
                return JsonResponse({'response': reply})
        except Exception as e:
            return JsonResponse({'response': f'Error: {str(e)}'}, status=500)
    return JsonResponse({'response': 'Invalid request'}, status=400)
