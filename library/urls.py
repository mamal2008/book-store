from django.urls import path, include
from .views import *

urlpatterns = [
    path('book/', show_book, name="show_book"),
    path('aouther/', show_aouther, name="show_aouther"),
    path('aouther_book/', show_aouther_book, name="show_aouther_book"),
    path('member/', show_member, name="show_member"),
    path('customer/', show_customer, name="show_customer"),
    path('manager/', show_manager, name="show_manager"),

    path('book_details/<int:id>', book_details, name="book_details"),
    path('aouther_details/<int:id>', aouther_details, name="aouther_details"),
    path('aouther_book_details/<int:id>',aouther_book_details, name="aouther_book_details"),
    path('member_details/<int:id>', member_details, name="member_details"),
    path('customer_details/<int:id>', customer_details, name="customer_details"),
    path('manager_details/<int:id>', manager_details, name="manager_details"),

    path('delete_book/<int:id>', delete_book, name="delete_book"),
    path('delete_aouther/<int:id>', delete_aouther, name="delete_aouther"),
    path('delete_aouther_book/<int:id>', delete_aouther_book, name="delete_aouther_book"),
    path('delete_member/<int:id>', delete_member, name="delete_member"),
    path('delete_customer/<int:id>', delete_customer, name="delete_customer"),
    path('delete_manager/<int:id>', delete_manager, name="delete_manager"),
    
    path('create_book/',create_book,name="create_book"),
    path('create_aouther/',create_aouther,name="create_aouther"),
    path('create_aouther_book/',create_aouther_book,name="create_aouther_book"),
    path('create_member/',create_member,name="create_member"),
    path('create_customer/',create_customer,name="create_customer"),
    path('create_manager/',create_manager,name="create_manager"),
    
    path('update_book/<int:id>',update_book,name="update_book"),
    path('update_aouther/<int:id>',update_aouther,name="update_aouther"),
    path('update_aouther_book/<int:id>',update_aouther_book,name="update_aouther_book"),
    path('update_member/<int:id>',update_member,name="update_member"),
    path('update_customer/<int:id>',update_customer,name="update_customer"),
    path('update_manager/<int:id>',update_manager,name="update_manager"),
]
