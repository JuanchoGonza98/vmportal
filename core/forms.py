from django import forms
from .models import VmRequest

class VmRequestForm(forms.ModelForm):
    class Meta:
        model = VmRequest
        fields = ['requester', 'vm_name', 'os_template', 'cpu', 'ram_mb', 'disk_gb', 'network']
