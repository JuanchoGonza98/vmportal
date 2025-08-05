from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, redirect
from .forms import VmRequestForm
from .models import VmRequest

def request_vm(request):
    if request.method == 'POST':
        form = VmRequestForm(request.POST)
        if form.is_valid():
            form.save()
            return render(request, 'core/thanks.html')  # simple confirmación
    else:
        form = VmRequestForm()
    return render(request, 'core/request_vm.html', {'form': form})
