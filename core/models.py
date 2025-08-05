from django.db import models

# Create your models here.
from django.db import models

class VmRequest(models.Model):
    STATUS_CHOICES = [
        ('PENDING', 'Pendiente'),
        ('IN_PROGRESS', 'En proceso'),
        ('DONE', 'Completado'),
        ('FAILED', 'Fallido'),
    ]

    requester = models.CharField(max_length=100)
    vm_name = models.CharField(max_length=100)
    os_template = models.CharField(max_length=100)
    cpu = models.IntegerField()
    ram_mb = models.IntegerField()
    disk_gb = models.IntegerField()
    network = models.CharField(max_length=100)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='PENDING')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.vm_name} ({self.status})"
