from django.shortcuts import render, redirect, get_object_or_404
from django.utils import timezone
from .models import LicensePlate, CarImage
from .forms import CarImageForm

def home(request):
    return render(request, "home.html")

def dashboard(request):
    plates = LicensePlate.objects.all().order_by("-created_at")
    return render(request, "dashboard.html", {
        "plates": plates
    })
from django.shortcuts import render, redirect
from .forms import CarImageForm
from .models import CarImage

def upload_car_image(request):
    if request.method == "POST":
        form = CarImageForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect("upload_car_image")  # หรือ redirect ไป dashboard
    else:
        form = CarImageForm()
    
    # แสดงรูปล่าสุดด้านล่าง (optional)
    images = CarImage.objects.all().order_by("-uploaded_at")
    
    return render(request, "upload_car_image.html", {"form": form, "images": images})

# ลบรูปจาก LicensePlate
def delete_plate(request, plate_id):
    plate = get_object_or_404(LicensePlate, id=plate_id)
    
    # ลบไฟล์รูปถ้ามี
    if plate.car_image:
        plate.car_image.delete(save=False)
    
    # ลบแถวในฐานข้อมูล
    plate.delete()
    
    return redirect("dashboard")


# แก้ไขรูป LicensePlate
def edit_plate_image(request, plate_id):
    plate = get_object_or_404(LicensePlate, id=plate_id)
    if request.method == "POST":
        form = CarImageForm(request.POST, request.FILES, instance=plate)
        if form.is_valid():
            form.save()
            return redirect("dashboard")
    else:
        form = CarImageForm(instance=plate)
    return render(request, "edit_car_image.html", {"form": form, "image": plate})
