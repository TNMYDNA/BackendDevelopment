# Experiment 15 — Django To-Do Application



**SAP ID:** 590014609

**Course:** Backend Development

---

## 🎯 Aim & Objectives

### Aim
To build a Django to-do application using models, migrations, templates, static files, and database-backed CRUD operations.

### Key Objectives
1. Create a Django project and application.
2. Define a `Task` model with status and timestamps.
3. Apply migrations and use SQLite through the Django ORM.
4. Render task data with Django templates.
5. Implement add, toggle, and delete actions.

---

## 📚 Theoretical Background

Django follows a Model-View-Template architecture. Models describe database records, views process requests and coordinate application logic, and templates render HTML responses. Migrations keep the database schema synchronized with model definitions.

This experiment is a Django-based to-do application that demonstrates models, migrations, templates, static files, and CRUD-style task actions.

## Features

- View tasks sorted by creation time.
- Add a new task.
- Mark tasks complete or incomplete.
- Delete tasks.
- Store task data in SQLite through Django's ORM.
- Use Django templates and static CSS styling.

## Setup

From the `Lab/Exp_15` directory, install Django and apply migrations:

```bash
python -m pip install django
python manage.py migrate
```

For a non-development environment, set a strong secret key before starting the application:

```bash
export DJANGO_SECRET_KEY="your-secret-key"
```

## Run the application

```bash
python manage.py runserver
```

While the server is running, enter `http://127.0.0.1:8000/` in your browser to view the task list.

## Routes

- `/` — display all tasks.
- `/add/` — add a task.
- `/toggle/<task_id>/` — toggle completion status.
- `/delete/<task_id>/` — delete a task.
- `/admin/` — Django administration interface.

---

## 💻 Practice Tasks

1. Create the Django project and `todo` application.
2. Define and migrate the `Task` model.
3. Display tasks ordered by creation time.
4. Add new tasks through a form.
5. Toggle completion status.
6. Delete tasks and verify the updated list.

---

## 📌 Conclusion

This experiment demonstrates a complete Django CRUD workflow with database persistence, server-rendered templates, static styling, and reusable URL patterns.


## How to Make (Step by Step)

1. Create the project folder and the files listed in this README.
2. Add the required HTML, CSS, JavaScript, server, database, or data logic.
3. Connect the files and implement the features described above.
4. Test each feature locally and correct any errors.

## Steps to Run

1. Open a terminal in this experiment folder.
2. Install the required dependencies, if any.
3. Start the local server or open the HTML file as described above.
4. Open the displayed local URL in a browser and test the application.

## 💡 Code Snippet

```python
def add_task(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        if title:
            Task.objects.create(title=title)
        return redirect('task_list')
    return render(request, 'todo/add_task.html')
```

<p style="text-align:center; margin-top:32px;"><a href="./README.pdf" download="README.pdf" style="display:inline-block; padding:18px 32px; border:2px solid #9aa7b2; border-radius:10px; background:#ffffff; color:#1f2937; font-size:24px; text-decoration:none;">PDF</a></p>

