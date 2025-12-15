from django.shortcuts import render
from .llm import get_llm_response

def index(request):
    response = None

    if request.method == "POST":
        topic = request.POST.get("topic")
        if topic:
            response = get_llm_response(topic)

    return render(request, "llm_app/index.html", {"response": response})
