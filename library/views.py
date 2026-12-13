from django.shortcuts import render, redirect
from .models import *

# show book


def show_book(request):
    all_books = Book.objects.all()
    return render(request, 'show_book.html', {"all_books": all_books})

# details book


def book_details(request, id):
    book = Book.objects.get(pk=id)
    return render(request, 'details_book.html', {"book": book})

# delete aouther


def delete_book(request, id):
    Book.objects.get(pk=id).delete()
    return redirect('show_book')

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
