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

#update book 


def update_book(request,id):
    book=Book.objects.get(pk=id)
    if request.method == "POST":
        form=BookForm(request.POST,instance=book)
        if form.is_valid():
            form.save()
            messages.success(request,"you update a book")
            return redirect('book_details',id)
    else:
        form=BookForm(instance=book)
    return render(request,'update_book.html',{'form':form})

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

#update aouther


def update_aouther(request,id):
    aouther=Aouther.objects.get(pk=id)
    if request.method == "POST":
        form=AoutherForm(request.POST,instance=aouther)
        if form.is_valid():
            form.save()
            messages.success(request,"you update a aouther")
            return redirect('aouther_details',id)
    else:
        form=AoutherForm(instance=aouther)
    return render(request,'update_aouther.html',{'form':form})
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

#update aouther book 


def update_aouther_book(request,id):
    aouther_book=AoutherBook.objects.get(pk=id)
    if request.method == "POST":
        form=AoutherBookForm(request.POST,instance=AoutherBook)
        if form.is_valid():
            form.save()
            messages.success(request,"you update a  aouther book")
            return redirect('aouther_book_details',id)
    else:
        form=AoutherBookForm(instance=aouther_book)
    return render(request,'update_aouther_book.html',{'form':form})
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

#update member


def update_member(request,id):
    member=Member.objects.get(pk=id)
    if request.method == "POST":
        form=MemberForm(request.POST,instance=member)
        if form.is_valid():
            form.save()
            messages.success(request,"you update a member")
            return redirect('member_details',id)
    else:
        form=MemberForm(instance=member)
    return render(request,'update_member.html',{'form':form})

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

#update customer 


def update_customer(request,id):
    customer=Customer.objects.get(pk=id)
    if request.method == "POST":
        form=CustomerForm(request.POST,instance=customer)
        if form.is_valid():
            form.save()
            messages.success(request,"you update a customer")
            return redirect('customer_details',id)
    else:
        form=CustomerForm(instance=customer)
    return render(request,'update_customer.html',{'form':form})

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

#update manager 


def update_manager(request,id):
    manager=Manager.objects.get(pk=id)
    if request.method == "POST":
        form=ManagerForm(request.POST,instance=manager)
        if form.is_valid():
            form.save()
            messages.success(request,"you update a manager")
            return redirect('manager_details',id)
    else:
        form=ManagerForm(instance=manager)
    return render(request,'update_manager.html',{'form':form})

# delete manager


def delete_manager(request, id):
    Manager.objects.get(id=id).delete()
    return redirect('show_manager')
