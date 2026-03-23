from django.shortcuts import render, redirect
from .models import Student, Bill, Payment
from django.db.models import Sum
from .utils import generate_bill_number, number_to_words


from django.db.models import Sum
from .models import Student, Payment

def dashboard(request):
    total_students = Student.objects.count()

    total_collection = Payment.objects.aggregate(
        Sum('amount_paid')
    )['amount_paid__sum'] or 0

    CLASS_FEES = {
        "Playgroup": 30000,
        "Nursery": 35000,
        "Jr.Kg": 40000,
        "Sr.Kg": 40000,
        "1st": 50000,
        "2nd": 60000,
    }

    total_pending = 0
    class_data = []

    for class_name, fee in CLASS_FEES.items():
        students = Student.objects.filter(class_name=class_name)

        total_fee = students.count() * fee

        paid = Payment.objects.filter(
            bill__student__class_name=class_name
        ).aggregate(Sum('amount_paid'))['amount_paid__sum'] or 0

        pending = total_fee - paid

        total_pending += pending  # ✅ IMPORTANT

        class_data.append({
            'class_name': class_name,
            'pending': pending
        })

    return render(request, 'dashboard.html', {
        'total_students': total_students,
        'total_collection': total_collection,
        'total_pending': total_pending,  # ✅ send this
        'class_data': class_data
    })


def students(request):
    query = request.GET.get('q')
    class_filter = request.GET.get('class_filter')

    students = Student.objects.all()

    if query:
        students = students.filter(name__icontains=query)

    if class_filter:
        students = students.filter(class_name=class_filter)

    CLASS_FEES = {
        "Playgroup": 30000,
        "Nursery": 35000,
        "Jr.Kg": 40000,
        "Sr.Kg": 40000,
        "1st": 50000,
        "2nd": 60000,
    }

    grouped_students = {}

    for student in students:
        total_fee = CLASS_FEES.get(student.class_name, 0)

        paid = Payment.objects.filter(bill__student=student).aggregate(
            Sum('amount_paid')
        )['amount_paid__sum'] or 0

        pending = total_fee - paid

        data = {
            'id': student.id,
            'name': student.name,
            'total': total_fee,
            'paid': paid,
            'pending': pending
        }

        if student.class_name not in grouped_students:
            grouped_students[student.class_name] = []

        grouped_students[student.class_name].append(data)

    return render(request, 'students.html', {
        'grouped_students': grouped_students,
        'query': query
    })

def add_student(request):
    if request.method == 'POST':
        Student.objects.create(
            name=request.POST['name'],
            class_name=request.POST['class_name'],
            parent_name=request.POST['parent_name'],
            phone=request.POST['phone']
        )
        return redirect('/students')
    return render(request, 'add_student.html')


def create_bill(request, id):
    student = Student.objects.get(id=id)

    # Class-wise fixed fees
    class_fees = {
        'Playgroup': 30000,
        'Nursery': 35000,
        'Jr.Kg': 40000,
        'Sr.Kg': 40000,
        '1st': 50000,
        '2nd': 60000,
    }

    if request.method == 'POST':
        amount = request.POST.get('amount')
        method = request.POST.get('method')

        if not amount:
            amount = class_fees.get(student.class_name, 0)

        bill = Bill.objects.create(
            bill_number=generate_bill_number(),
            student=student,
            total_amount=amount
        )

        Payment.objects.create(
            bill=bill,
            amount_paid=amount,
            payment_method=request.POST['method']
        )

        return redirect(f'/bill/{bill.id}')

    return render(request, 'create_bill.html', {
        'student': student,
        'default_fee': class_fees.get(student.class_name, 0)
    })


def bill_detail(request, id):
    bill = Bill.objects.get(id=id)
    amount_words = number_to_words(int(bill.total_amount))
    payment = Payment.objects.filter(bill=bill).first()
    
    return render(request, 'bill_detail.html', {
        'bill': bill,
        'amount_words': amount_words,
        'payment' : payment
    })
