from django.urls import path, include
from .views import *

urlpatterns = [
    path('book/', ShowBook.as_view(), name="show_book"),
    path('aouther/', ShowAouther.as_view(), name="show_aouther"),
    path('aouther_book/', ShowAoutherBook.as_view(), name="show_aouther_book"),
    path('member/', ShowMember.as_view(), name="show_member"),
    path('customer/', ShowCustomer.as_view(), name="show_customer"),
    path('manager/', ShowManager.as_view(), name="show_manager"),

    path('book_details/<int:id>', BookDetalis.as_view(), name="book_details"),
    path('aouther_details/<int:id>', AoutherDetails.as_view(), name="aouther_details"),
    path('aouther_book_details/<int:id>',AoutherBookDetails.as_view(), name="aouther_book_details"),
    path('member_details/<int:id>', MemberDetails.as_view(), name="member_details"),
    path('customer_details/<int:id>', CustomerDetails.as_view(), name="customer_details"),
    path('manager_details/<int:id>', ManagerDetails.as_view(), name="manager_details"),

    path('delete_book/<int:id>', DeleteBook.as_view(), name="delete_book"),
    path('delete_aouther/<int:id>', DeleteAouther.as_view(), name="delete_aouther"),
    path('delete_aouther_book/<int:id>', DeleteAoutherBook.as_view(), name="delete_aouther_book"),
    path('delete_member/<int:id>', DeleteMember.as_view(), name="delete_member"),
    path('delete_customer/<int:id>', DeleteCustomer.as_view(), name="delete_customer"),
    path('delete_manager/<int:id>', DeleteManager.as_view(), name="delete_manager"),
    
    path('create_book/',CreateBook.as_view(),name="create_book"),
    path('create_aouther/',CreateAouther.as_view(),name="create_aouther"),
    path('create_aouther_book/',CreateAoutherBook.as_view(),name="create_aouther_book"),
    path('create_member/',CreateMember.as_view(),name="create_member"),
    path('create_customer/',CreateCustomer.as_view(),name="create_customer"),
    path('create_manager/',CreateManager.as_view(),name="create_manager"),
    
    path('update_book/<int:id>',UpdateBook.as_view(),name="update_book"),
    path('update_aouther/<int:id>',UpdateAouther.as_view(),name="update_aouther"),
    path('update_aouther_book/<int:id>',UpdateAoutherBook.as_view(),name="update_aouther_book"),
    path('update_member/<int:id>',UpdateMember.as_view(),name="update_member"),
    path('update_customer/<int:id>',UpdateCustomer.as_view(),name="update_customer"),
    path('update_manager/<int:id>',UpdateManager.as_view(),name="update_manager"),
]
