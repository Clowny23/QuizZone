from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .chatbot import get_bot_response
import json

@csrf_exempt
def chatbot_response(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            user_message = data.get('message', '')
            response = get_bot_response(user_message)
            return JsonResponse({'response': response})
        except Exception as e:
            return JsonResponse({'response': 'Something went wrong. Try again!'})
    return JsonResponse({'error': 'Invalid request'}, status=400)