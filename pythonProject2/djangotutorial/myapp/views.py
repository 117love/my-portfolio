from django.shortcuts import render

def index(request):
    style = ""
    if request.method == "POST":
        style = request.POST.get("style", "")
    return render(request, "myapp/index.html", {"style": style})
