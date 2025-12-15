from django.contrib import messages
from django.db import transaction
from django.shortcuts import get_object_or_404
from django.shortcuts import redirect
from django.urls import reverse
from django.utils.dateparse import parse_date, parse_time

from .models import Patient, Doctor, Appointment


# Other views
def home(request):
    return render(request, 'index.html')

def about(request):
    return render(request, 'about.html')

def service(request):
    return render(request, 'service.html')

def doctor(request):
    return render(request, 'doctor.html')

def confirmation(request):
    return render(request, 'confirmation.html')

def documentation(request):
    return render(request, 'documentation.html')

def department(request):
    return render(request, 'department.html')

def contact(request):
    return render(request, 'contact.html')

def blog(request):
    return render(request, 'blog-single.html')


# Dashboard view
def dashboard(request):
    patients_count = Patient.objects.count()
    doctors_count = Doctor.objects.count()
    appointments_count = Appointment.objects.count()
    upcoming = Appointment.objects.order_by('date', 'time')[:10]
    return render(request, 'dashboard.html', {
        'patients_count': patients_count,
        'doctors_count': doctors_count,
        'appointments_count': appointments_count,
        'upcoming': upcoming,
    })


def appointment(request):
    doctors = Doctor.objects.all()

    if request.method == 'POST':
        name = request.POST.get('name')
        phone = request.POST.get('phone')
        message = request.POST.get('message')
        date_str = request.POST.get('date')
        time_str = request.POST.get('time')
        doctor_name = request.POST.get('doctor')

        if not name or not phone or not date_str or not time_str:
            messages.error(request, "Please fill all required fields")
            return redirect('my_appointment')

        date = parse_date(date_str)
        time = parse_time(time_str)
        doctor = Doctor.objects.filter(name=doctor_name).first() if doctor_name else None

        try:
            with transaction.atomic():
                patient = Patient.objects.create(
                    name=name,
                    phone=phone,
                    message=message,
                    date=date,
                    time=time
                )

                Appointment.objects.create(
                    patient=patient,
                    doctor=doctor,
                    date=date,
                    time=time
                )
        except:
            messages.error(request, "Error saving appointment")
            return redirect('my_appointment')

        return redirect(reverse('confirmation'))

    return render(request, 'appointment.html', {'doctors': doctors})

def confirmation(request):
    return render(request, 'confirmation.html')
from django.shortcuts import render
from .models import Contact

def contact(request):
    message = None  # Success message
    error = None    # Error message
    form_data = {}  # Preserve form data in case of errors

    if request.method == "POST":
        name = request.POST.get('name')
        email = request.POST.get('email')
        subject = request.POST.get('subject')
        phone = request.POST.get('phone')
        message_text = request.POST.get('message')

        form_data = {
            'name': name,
            'email': email,
            'subject': subject,
            'phone': phone,
            'message': message_text,
        }

        # Basic validation
        if not name or not email or not message_text:
            error = "Please fill all required fields."
        else:
            # Save the contact to the database
            Contact.objects.create(
                name=name,
                email=email,
                subject=subject,
                phone=phone,
                message=message_text
            )
            message = "Thank you! Your message has been received."
            form_data = {}  # Clear form after success

    return render(request, 'contact.html', {
        'message': message,
        'error': error,
        'form_data': form_data
    })



def patient_list(request):
    patients = Patient.objects.all()
    return render(request, 'patients_list.html', {'patients': patients})

def patient_create(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        phone = request.POST.get('phone')
        message = request.POST.get('message')
        date = request.POST.get('date')
        time = request.POST.get('time')
        Patient.objects.create(name=name, phone=phone, message=message, date=date, time=time)
        messages.success(request, "Patient added successfully")
        return redirect('patient_list')
    return render(request, 'patient_form.html')

def patient_update(request, pk):
    patient = get_object_or_404(Patient, pk=pk)
    if request.method == 'POST':
        patient.name = request.POST.get('name')
        patient.phone = request.POST.get('phone')
        patient.message = request.POST.get('message')
        patient.date = request.POST.get('date')
        patient.time = request.POST.get('time')
        patient.save()
        messages.success(request, "Patient updated successfully")
        return redirect('patient_list')
    return render(request, 'patient_form.html', {'patient': patient})

def patient_delete(request, pk):
    patient = get_object_or_404(Patient, pk=pk)
    patient.delete()
    messages.success(request, "Patient deleted successfully")
    return redirect('patient_list')


# ------------------ DOCTOR ------------------

def doctor_list(request):
    doctors = Doctor.objects.all()
    return render(request, 'doctors_list.html', {'doctors': doctors})

def doctor_create(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        specialization = request.POST.get('specialization')
        contact = request.POST.get('contact')
        Doctor.objects.create(name=name, specialization=specialization, contact=contact)
        messages.success(request, "Doctor added successfully")
        return redirect('doctor_list')
    return render(request, 'doctor_form.html')

def doctor_update(request, pk):
    doctor = get_object_or_404(Doctor, pk=pk)
    if request.method == 'POST':
        doctor.name = request.POST.get('name')
        doctor.specialization = request.POST.get('specialization')
        doctor.contact = request.POST.get('contact')
        doctor.save()
        messages.success(request, "Doctor updated successfully")
        return redirect('doctor_list')
    return render(request, 'doctor_form.html', {'doctor': doctor})

def doctor_delete(request, pk):
    doctor = get_object_or_404(Doctor, pk=pk)
    doctor.delete()
    messages.success(request, "Doctor deleted successfully")
    return redirect('doctor_list')


# ------------------ APPOINTMENT ------------------

def appointment_list(request):
    appointments = Appointment.objects.all()
    return render(request, 'appointments_list.html', {'appointments': appointments})

def appointment_update(request, pk):
    appointment = get_object_or_404(Appointment, pk=pk)
    doctors = Doctor.objects.all()
    if request.method == 'POST':
        appointment.doctor_id = request.POST.get('doctor')
        appointment.date = request.POST.get('date')
        appointment.time = request.POST.get('time')
        appointment.status = request.POST.get('status')
        appointment.save()
        messages.success(request, "Appointment updated successfully")
        return redirect('appointment_list')
    return render(request, 'appointment_form.html', {'appointment': appointment, 'doctors': doctors})

def appointment_delete(request, pk):
    appointment = get_object_or_404(Appointment, pk=pk)
    appointment.delete()
    messages.success(request, "Appointment deleted successfully")
    return redirect('appointment_list')

def appointment_confirmation(request):
    # Optionally, you can pass context like the patient or appointment info
    return render(request, 'confirmation.html')
