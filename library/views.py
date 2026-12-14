from django.shortcuts import render, redirect
from .models import *
from .forms import *
from django.contrib import messages

#show home

def show_home(request):
    return render(request,'show_home.html')




# create book


def create_book(request):
    if request.method == "POST":
        form = BookForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request,"you add a book")
            return redirect('show_book')
    else:
        form = BookForm()
    return render(request, 'create_book.html', {"form": form})

# show book


def show_book(request):
    all_books = Book.objects.all()
    return render(request, 'show_book.html', {"all_books": all_books})

# details book


def book_details(request, id):
    book = Book.objects.get(pk=id)
    return render(request, 'details_book.html', {"book": book})

# delete book


def delete_book(request, id):
    Book.objects.get(pk=id).delete()
    return redirect('show_book')

# create aouther


def create_aouther(request):
    if request.method == "POST":
        form = AoutherForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request,"you add a aouther")
            return redirect('show_aouther')
    else:
         form = AoutherForm()
    return render(request, 'create_aouther.html', {"form": form})

# show aouther


def show_aouther(request):
    all_aouthers = Aouther.objects.all()
    return render(request, 'show_aouther.html', {"all_aouthers": all_aouthers})

# details aouther


def aouther_details(request, id):
    aouther = Aouther.objects.get(pk=id)
    return render(request, 'details_aouther.html', {"aouther": aouther})

# delete aouther


def delete_aouther(request, id):
    Aouther.objects.get(pk=id).delete()
    return redirect('show_aouther')

# create aouther book


def create_aouther_book(request):
    if request.method == "POST":
        form = AoutherBookForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request,"you add a aouther book")
            return redirect('show_aouther_book')
    else:
        form = AoutherBookForm()
    return render(request, 'create_aouther_book.html', {"form": form})

# show aouther book


def show_aouther_book(request):
    all_aouther_books = AoutherBook.objects.all()
    return render(request, 'show_aouther_book.html', {"all_aouther_books": all_aouther_books})

# details aouther book


def aouther_book_details(request, id):
    aouther_book = AoutherBook.objects.get(pk=id)
    return render(request, 'details_aouther_book.html', {"aouther_book": aouther_book})

# delete aouther book


def delete_aouther_book(request, id):
    AoutherBook.objects.get(pk=id).delete()
    return redirect('show_aouther_book')

# create member


def create_member(request):
    if request.method == "POST":
        form = MemberForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request,"you add a member")
            return redirect('show_member')
    else:
        form = MemberForm()
    return render(request, 'create_member.html', {"form": form})

# show member


def show_member(request):
    all_members = Member.objects.all()
    return render(request, 'show_member.html', {"all_members": all_members})

# details member


def member_details(request, id):
    member = Member.objects.get(pk=id)
    return render(request, 'details_member.html', {"member": member})

# delete member


def delete_member(request, id):
    Member.objects.get(pk=id).delete()
    return redirect('show_member')

# create customer


def create_customer(request):
    if request.method == "POST":
        form = CustomerForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request,"you add a customer")
            return redirect('show_customer')
    else:
        form = CustomerForm()
    return render(request, 'create_customer.html', {"form": form})

# show customer


def show_customer(request):
    all_customers = Customer.objects.all()
    return render(request, 'show_customer.html', {"all_customers": all_customers})

# details customer


def customer_details(request, id):
    customer = Customer.objects.get(pk=id)
    return render(request, 'details_customer.html', {"customer": customer})

# delete customer


def delete_customer(request, id):
    Customer.objects.get(pk=id).delete()
    return redirect('show_customer')

# create manager


def create_manager(request):
    if request.method == "POST":
        form = ManagerForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request,"you add a manager")
            return redirect('show_manager')
    else:
        form = ManagerForm()
    return render(request, 'create_manager.html', {"form": form})

# show manager


def show_manager(request):
    all_managers = Manager.objects.all()
    return render(request, 'show_manager.html', {"all_managers": all_managers})

# details manager


def manager_details(request, id):
    manager = Manager.objects.get(pk=id)
    return render(request, 'details_manager.html', {"manager": manager})

# delete manager


def delete_manager(request, id):
    Manager.objects.get(id=id).delete()
    return redirect('show_manager')
