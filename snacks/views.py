from django.shortcuts import render

def snack_stall_view(request):
    return render(request, 'snack_stall.html')
