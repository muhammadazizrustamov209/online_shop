from django.shortcuts import render, redirect
from .models import Customer

def customer_list(request):
    customers = Customer.objects.all()
    return render(request, "myapp/index.html", {"customers": customers})


def customer_create(request):
    if request.method == "POST":
        first_name = request.POST.get("first_name")
        last_name = request.POST.get("last_name")
        email = request.POST.get("email")
        phone = request.POST.get("phone")
        address = request.POST.get("address")

        Customer.objects.create(
            first_name=first_name,
            last_name=last_name,
            email=email,
            phone=phone,
            address=address
        )
        return redirect("customer_list")

    return render(request, "myapp/create.html")
