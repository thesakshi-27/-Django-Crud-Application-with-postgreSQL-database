from django.shortcuts import render, redirect
from crud_app.models import Tbl_student

# Create your views here.
def create(request):
    if request.method =='POST':
        # DATA CREATION CODE
        print(request.POST, '============== POST DATA FOR CREATION\n\n')

        e_email = request.POST.get('emp_email')
        e_pass = request.POST.get('emp_pass')
        
        qs = Tbl_student.objects.create(
            email=e_email,
            password=e_pass,
            
        )

        print(qs.id, '========== id \n\n')

        if qs:
            return redirect('/retrieve/')

    else:
        return render(request, 'crud_op.html')


def retrieve_all(request):
    qs=Tbl_student.objects.all()
    context={'student_data':qs}
    return render (request, 'retrieve.html',context)


def delete(request, emp_id):
    qs=Tbl_student.objects.filter(id=emp_id).delete()
    if qs:
        return redirect('/retrieve/')


def update(request, emp_id):
    if request.method=='POST':
        print(request.POST,'==========\n')
        e_email = request.POST.get('emp_email')
        e_pass = request.POST.get('emp_pass')
        qs=Tbl_student.objects.filter(id=emp_id).update(email=e_email,
            password=e_pass,)
        if qs:
            return redirect('/retrieve/')

    else:
        qs=Tbl_student.objects.get(id=emp_id)
        if qs:
            return render(request, "update.html", {'emp_update_data':qs})