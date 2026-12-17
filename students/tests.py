from django.test import TestCase
from django.urls import reverse

from students.models import Student


class EditStudentViewTests(TestCase):
    def setUp(self):
        self.student = Student.objects.create(
            roll_number='S-100',
            student_name='Alex Student',
            age=20,
            gender='Other',
            department='Science',
            email='alex@example.com',
            phone='555-0100',
            marks=87.50,
        )

    def test_list_and_add_views_render_expected_templates(self):
        response = self.client.get(reverse('student_list'))
        self.assertTemplateUsed(response, 'student_list.html')

        response = self.client.get(reverse('add_student'))
        self.assertTemplateUsed(response, 'add_student.html')

    def test_edit_form_displays_current_values(self):
        response = self.client.get(
            reverse('edit_student', args=[self.student.pk])
        )

        self.assertTemplateUsed(response, 'edit_student.html')
        self.assertContains(response, 'Edit Student')
        self.assertContains(response, 'S-100')
        self.assertContains(response, 'Alex Student')
        self.assertContains(response, 'alex@example.com')
        self.assertContains(response, 'csrfmiddlewaretoken')

    def test_edit_form_displays_field_validation_errors(self):
        response = self.client.post(
            reverse('edit_student', args=[self.student.pk]),
            {'roll_number': ''},
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'This field is required.')
        self.assertContains(response, 'invalid-feedback d-block')

    def test_delete_confirmation_renders_csrf_protected_post_form(self):
        response = self.client.get(
            reverse('delete_student', args=[self.student.pk])
        )

        self.assertTemplateUsed(
            response,
            'students/student_confirm_delete.html',
        )
        self.assertContains(response, 'method="post"')
        self.assertContains(response, 'csrfmiddlewaretoken')

    def test_delete_post_removes_student(self):
        response = self.client.post(
            reverse('delete_student', args=[self.student.pk])
        )

        self.assertRedirects(response, reverse('student_list'))
        self.assertFalse(Student.objects.filter(pk=self.student.pk).exists())
