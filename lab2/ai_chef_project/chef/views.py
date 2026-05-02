from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .services import analyze_text, analyze_image

def analyze_text_view(request):
    user_input = request.GET.get("input", "")
    res = analyze_text(user_input)

    return JsonResponse({
        "meal_analysis": str(res["messages"][-1].content)
    })


@csrf_exempt
def analyze_image_view(request):
    image = request.FILES["image"]

    with open("temp.jpg", "wb") as f:
        for chunk in image.chunks():
            f.write(chunk)

    res = analyze_image("temp.jpg")

    return JsonResponse({
        "meal_analysis": str(res["messages"][-1].content)
    })