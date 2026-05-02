from django.contrib.auth.models import User
from tasks.models import Task

user1, created1 = User.objects.get_or_create(username='ivan')
if created1:
    user1.set_password('pass123')
    user1.save()

user2, created2 = User.objects.get_or_create(username='olena')
if created2:
    user2.set_password('pass123')
    user2.save()

task = Task.objects.create(
    title="Вивчити Django",
    description="Розібратися з моделями",
    assigned_to=user1
)

task.status = 'completed'
task.save()

task.assigned_to = user2
task.save()

print(task.title + " призначено для " + task.assigned_to.username)