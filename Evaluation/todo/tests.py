from django.test import TestCase
from django.urls import reverse
from .models import Task


class TaskCRUDTests(TestCase):
    def test_create_view_update_toggle_delete_task(self):
        # Create
        response = self.client.post(reverse('add_task'), {'title': 'Dockerize Todo App'})
        self.assertRedirects(response, reverse('task_list'))
        task = Task.objects.get(title='Dockerize Todo App')
        self.assertFalse(task.completed)

        # View
        response = self.client.get(reverse('task_list'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Dockerize Todo App')

        # Update
        response = self.client.post(
            reverse('edit_task', args=[task.id]),
            {'title': 'Containerized Todo App'},
        )
        self.assertRedirects(response, reverse('task_list'))
        task.refresh_from_db()
        self.assertEqual(task.title, 'Containerized Todo App')

        # Complete (toggle)
        response = self.client.get(reverse('toggle_task', args=[task.id]))
        self.assertRedirects(response, reverse('task_list'))
        task.refresh_from_db()
        self.assertTrue(task.completed)

        # Delete
        response = self.client.get(reverse('delete_task', args=[task.id]))
        self.assertRedirects(response, reverse('task_list'))
        self.assertFalse(Task.objects.filter(id=task.id).exists())
