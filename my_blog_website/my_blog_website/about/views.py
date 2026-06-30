from django.http import HttpResponse

def home_view(request):
    if request.method == 'POST':
        return HttpResponse("You must have POSTed something")
    else:
        return HttpResponse(request.method)

#Challenge: Add the new about_me view
def about_me(request):
    return HttpResponse("This would be the about page")
