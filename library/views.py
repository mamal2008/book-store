from django.shortcuts import render, redirect
from .models import *
from .forms import *
from django.contrib import messages
from django.views import View
from django.views.generic import *
from django.urls import reverse_lazy


# show home


class Home(View):
    def get(self, request):
        return render(request, "show_home.html")


# create book

class CreateBook(CreateView):
    model=Book
    template_name="create_book.html"
    form_class=BookForm
    success_url=reverse_lazy("show_book")
    
    def form_valid(self, form):
        messages.success(self.request,'you add a book')
        return super().form_valid(form)
    


# show book

class ShowBook(ListView):
    model=Book
    template_name="show_book.html"
    context_object_name="all_books"
    
# details book

class BookDetails(DetailView):
    model=Book
    template_name="details_book.html"
    context_object_name="book"
    pk_url_kwarg="id"

# delete book

class DeleteBook(DeleteView):
    model=Book
    template_name="delete_book.html"
    success_url=reverse_lazy("show_book")
    pk_url_kwarg="id"
        
    def form_valid(self, form):
        messages.success(self.request,'you delete a book')
        return super().form_valid(form)

#update book

class UpdateBook(UpdateView):
    model=Book
    template_name="update_book.html"
    form_class=BookForm
    pk_url_kwarg="id"
    context_object_name="book"
    
    def get_success_url(self):
        return reverse_lazy("book_details",kwargs={"id":self.object.id})
    
        
    def form_valid(self, form):
        messages.success(self.request,'you update a book')
        return super().form_valid(form)
    
# create aouther

class CreateAouther(CreateView):
    model=Aouther
    form_class=AoutherForm
    template_name="create_aouther.html"
    success_url=reverse_lazy("show_aouther")
    
        
    def form_valid(self, form):
        messages.success(self.request,'you add a aouther')
        return super().form_valid(form)

# show aouther

class ShowAouther(ListView):
    model=Aouther
    template_name="show_aouther.html"
    context_object_name="all_aouthers"

# details aouther

class AoutherDetails(DetailView):
    model=Aouther
    template_name="details_aouther.html"
    context_object_name="aouther"
    pk_url_kwarg="id"

# delete aouther

class DeleteAouther(DeleteView):
    model=Aouther
    template_name="delete_aouther.html"
    context_object_name="aouther"
    pk_url_kwarg="id"
    success_url=reverse_lazy("show_aouther")
    
    def form_valid(self, form):
        messages.success(self.request,'you delete a aouther')
        return super().form_valid(form)


#update aouther

class UpdateAouther(UpdateView):
    model=Aouther
    form_class=AoutherForm
    template_name="update_aouther.html"
    context_object_name="aouther"
    pk_url_kwarg="id"
    
    def get_success_url(self):
        return reverse_lazy("aouther_details",kwargs={"id":self.object.id})
    
    def form_valid(self, form):
        messages.success(self.request,'you update a aouther')
        return super().form_valid(form)
    

    
# create aouther book

class CreateAoutherBook(CreateView):
    model=AoutherBook
    form_class=AoutherBookForm
    success_url=reverse_lazy("show_aouther_book")
    template_name="create_aouther_book.html"
    
    def form_valid(self, form):
        messages.success(self.request,'you create a aouther book')
        return super().form_valid(form)


# show aouther book

class ShowAoutherBook(ListView):
    model=AoutherBook
    template_name="show_aouther_book.html"
    context_object_name="all_aouther_books"


# details aouther book

class AoutherBookDetails(DetailView):
    model=AoutherBook
    template_name="details_aouther_book.html"
    context_object_name="aouther_book"
    pk_url_kwarg="id"
    


#update aouther book 

class UpdateAoutherBook(UpdateView):
    model=AoutherBook
    form_class=AoutherBookForm
    pk_url_kwarg="id"
    context_object_name="aouther_book"
    template_name="update_aouther_book.html"
    
    def get_success_url(self):
        return reverse_lazy("aouther_book_details",kwargs={"id":self.object.id})
    
    def form_valid(self, form):
        messages.success(self.request,"you update a aouther book")
        return super().form_valid(form)
    

# delete aouther book

class DeleteAoutherBook(DeleteView):
    model=AoutherBook
    success_url=reverse_lazy("show_aouther_book")
    template_name="delete_aouther_book.html"
    context_object_name="aouther_book"
    pk_url_kwarg="id"
    
    def form_valid(self, form):
        messages.success(self.request,"you update a aouther book")    
        return super().form_valid(form)
    


# create member

class CreateMember(CreateView):
    model=Member
    form_class=MemberForm
    template_name="create_member.html"
    success_url=reverse_lazy("show_member")


# show member

class ShowMember(ListView):
    model=Member
    context_object_name="all_members"
    template_name="show_member.html"
    

# details member

class MemberDetails(DetailView):
    model=Member
    template_name="details_member.html"
    context_object_name="member"
    pk_url_kwarg="id"

# delete member

class DeleteMember(DeleteView):
    model=Member
    context_object_name="member"
    template_name="delete_member.html"
    pk_url_kwarg="id"
    
    def form_valid(self, form):
        messages.success(self.request,"you delete a member")
        return super().form_valid(form)
    
    def get_success_url(self):
        return reverse_lazy("show_member")

#update member

class UpdateMember(UpdateView):
    model=Member
    form_class=MemberForm
    template_name="update_member.html"
    context_object_name="member"
    pk_url_kwarg="id"
    
    def form_valid(self, form):
        messages.success(self.request,"you delete a member")
        return super().form_valid(form)
    
    def get_success_url(self):
        return reverse_lazy("member_details",kwargs={"id":self.object.id})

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