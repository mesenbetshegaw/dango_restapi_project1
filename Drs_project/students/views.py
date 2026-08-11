from django.http import HttpResponse

# Create your views here.
def student_list(request):
    return HttpResponse("<h1>Student List</h1><p>This is the student list page.</p>")
