from django.shortcuts import render, redirect
from .models import *
from .forms import *
from django.contrib import messages
from django.views import View
# show home


class Home(View):
    def get(self, request):
        return render(request, "show_home.html")


# create book

class CreateBook(View):
    def post(self, request):
        form = BookForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "you add a book")
            return redirect('show_book')

    def get(self, request):
        form = BookForm()
        return render(request, 'create_book.html', {"form": form})


# show book


class ShowBook(View):
    def get(self, request):
        all_books = Book.objects.all()
        return render(request, 'show_book.html', {"all_books": all_books})
# details book


class BookDetalis(View):
    def get(self, request, id):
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

class DeleteBook(View):
    def post(self,request,id):
        Book.objects.get(pk=id).delete()
        return redirect("show_book")
    def get(self,request,id):
        book=Book.objects.get(pk=id)
        return render(request,'delete_book.html',{"book":book})

#update book

class UpdateBook(View):
    def post(self,request,id):
        book=Book.objects.get(pk=id)
        form=BookForm(request.POST,instance=book)
        if form.is_valid():
            form.save()
            messages.success(request, "you update a book")
            return redirect("book_details",id=id)
        else:
            messages.error(request, "not valid")
            return render(request, 'update_book.html', {'form': form,"book":book})
    def get(self,request,id):
        book=Book.objects.get(pk=id)
        form=BookForm(instance=book)
        return render(request,'update_book.html',{"form":form,"book":book})
    
# create aouther

class CreateAouther(View):
    def post(self, request):
        form = AoutherForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "you add a aouther")
            return redirect('show_aouther')

    def get(self, request):
        form = AoutherForm()
        return render(request, 'create_aouther.html', {"form": form})

# show aouther

class ShowAouther(View):
    def get(self, request):
        all_aouthers = Aouther.objects.all()
        return render(request, 'show_aouther.html', {"all_aouthers": all_aouthers})

# details aouther

class AoutherDetails(View):
    def get(self, request, id):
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

class DeleteAouther(View):
    def post(self,request,id):
        Aouther.objects.get(pk=id).delete()
        return redirect("show_aouther")
    def get(self,request,id):
        aouther=Aouther.objects.get(pk=id)
        return render(request,'delete_aouther.html',{"aouther":aouther})
#update aouther

class UpdateAouther(View):
    def post(self,request,id):
        aouther=Aouther.objects.get(pk=id)
        form=AoutherForm(request.POST,instance=aouther)
        if form.is_valid():
            form.save()
            messages.success(request, "you update a aouther")
            return redirect("aouther_details",id=id)
        else:
            messages.error(request, "not valid")
            return render(request, 'update_aouther.html', {'form': form,"aouther":aouther})
    def get(self,request,id):
        aouther=Aouther.objects.get(pk=id)
        form=AoutherForm(instance=aouther)
        return render(request,'update_aouther.html',{"form":form,"aouther":aouther})
    
# create aouther book

class CreateAoutherBook(View):
    def post(self, request):
        form = AoutherBookForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "you add a aouther book")
            return redirect('show_aouther_book')

    def get(self, request):
        form = AoutherBookForm()
        return render(request, 'create_aouther_book.html', {"form": form})

# show aouther book

class ShowAoutherBook(View):
    def get(self, request):
        all_aouther_books = AoutherBook.objects.all()
        return render(request, 'show_aouther_book.html', {"all_aouther_books": all_aouther_books})

# details aouther book

class AoutherBookDetails(View):
    def get(self, request, id):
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

class DeleteAoutherBook(View):
    def post(self,request,id):
        AoutherBook.objects.get(pk=id).delete()
        return redirect("show_aouther_book")
    def get(self,request,id):
        aouther_book=AoutherBook.objects.get(pk=id)
        return render(request,'delete_aouther_book.html',{"aouther_book":aouther_book})
#update aouther book

class UpdateAoutherBook(View):
    def post(self,request,id):
        aouther_book=AoutherBook.objects.get(pk=id)
        form=AoutherBookForm(request.POST,instance=aouther_book)
        if form.is_valid():
            form.save()
            messages.success(request, "you update a aouther book")
            return redirect("book_details",id=id)
        else:
            messages.error(request, "not valid")
            return render(request, 'update_aouther_book.html', {'form': form,"aouther_book":aouther_book})
    def get(self,request,id):
        aouther_book=AoutherBook.objects.get(pk=id)
        form=AoutherBookForm(instance=aouther_book)
        return render(request,'update_aouther_book.html',{"form":form,"aouther_book":aouther_book})
    
# create member

class CreateMember(View):
    def post(self, request):
        form = MemberForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "you add a member")
            return redirect('show_membre')

    def get(self, request):
        form = MemberForm()
        return render(request, 'create_member.html', {"form": form})

# show member

class ShowMember(View):
    def get(self, request):
        all_members = Member.objects.all()
        return render(request, 'show_member.html', {"all_members": all_members})

# details member

class MemberDetails(View):
    def get(self, request, id):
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

class DeleteMember(View):
    def post(self,request,id):
        Member.objects.get(pk=id).delete()
        return redirect("show_member")
    def get(self,request,id):
        member=Member.objects.get(pk=id)
        return render(request,'delete_member.html',{"member":member})

#update member

class UpdateMember(View):
    def post(self,request,id):
        member=Member.objects.get(pk=id)
        form=MemberForm(request.POST,instance=member)
        if form.is_valid():
            form.save()
            messages.success(request, "you update a member")
            return redirect("member_details",id=id)
        else:
            messages.error(request, "not valid")
            return render(request, 'update_member.html', {'form': form,"member":member})
    def get(self,request,id):
        member=Member.objects.get(pk=id)
        form=MemberForm(instance=member)
        return render(request,'update_member.html',{"form":form,"member":member})
    
# create customer

class CreateCustomer(View):
    def post(self, request):
        form = CustomerForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "you add a customer")
            return redirect('show_customer')

    def get(self, request):
        form = CustomerForm()
        return render(request, 'create_customer.html', {"form": form})

# show customer

class ShowCustomer(View):
    def get(self, request):
        all_customers = Customer.objects.all()
        return render(request, 'show_customer.html', {"all_customers": all_customers})

# details customer

class CustomerDetails(View):
    def get(self, request, id):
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

class DeleteCustomer(View):
    def post(self,request,id):
        Customer.objects.get(pk=id).delete()
        return redirect("show_customer")
    def get(self,request,id):
        customer=Customer.objects.get(pk=id)
        return render(request,'delete_customer.html',{"customer":customer})

#update customer

class UpdateCustomer(View):
    def post(self,request,id):
        customer=Customer.objects.get(pk=id)
        form=CustomerForm(request.POST,instance=customer)
        if form.is_valid():
            form.save()
            messages.success(request, "you update a customer")
            return redirect("customer_details",id=id)
        else:
            messages.error(request, "not valid")
            return render(request, 'update_customer.html', {'form': form})
    def get(self,request,id):
        customer=Customer.objects.get(pk=id)
        form=CustomerForm(instance=customer)
        return render(request,'update_customer.html',{"form":form,"customer":customer})
    
# create manager

class CreateManager(View):
    def post(self, request):
        form = ManagerForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "you add a manager")
            return redirect('show_manager')

    def get(self, request):
        form = ManagerForm()
        return render(request, 'create_manager.html', {"form": form})

# show manager

class ShowManager(View):
    def get(self, request):
        all_managers = Manager.objects.all()
        return render(request, 'show_manager.html', {"all_managers": all_managers})

# details manager

class ManagerDetails(View):
    def get(self, request, id):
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

class DeleteManager(View):
    def post(self,request,id):
        Manager.objects.get(pk=id).delete()
        return redirect("show_manager")
    def get(self,request,id):
        manager=Manager.objects.get(pk=id)
        return render(request,'delete_manager.html',{"manager":manager})

#update manager

class UpdateManager(View):
    def post(self,request,id):
        manager=Manager.objects.get(pk=id)
        form=ManagerForm(request.POST,instance=manager)
        if form.is_valid():
            form.save()
            messages.success(request, "you update a manager")
            return redirect("manager_details",id=id)
        else:
            messages.error(request, "not valid")
            return render(request, 'update_manager.html', {'form': form,"manager":manager})
    def get(self,request,id):
        manager=Manager.objects.get(pk=id)
        form=ManagerForm(instance=manager)
        return render(request,'update_manager.html',{"form":form,"manager":manager})