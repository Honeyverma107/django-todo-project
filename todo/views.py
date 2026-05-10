
from django.shortcuts import render, redirect
from .models import Task


# Home page
def home(request):

    # Add task
    if request.method == "POST":

        title = request.POST.get('title')

        Task.objects.create(
            title=title
        )

        return redirect('/')

    tasks = Task.objects.all()

    return render(
        request,
        'home.html',
        {'tasks': tasks}
    )


# Delete task
def delete_task(request, id):

    task = Task.objects.get(id=id)

    task.delete()

    return redirect('/')


# Update task
def update_task(request, id):

    task = Task.objects.get(id=id)

    # when button clicked
    if request.method == "POST":

        new_title = request.POST.get('title')

        task.title = new_title

        task.save()

        return redirect('/')

    return render(
        request,
        'update.html',
        {'task': task}
    )