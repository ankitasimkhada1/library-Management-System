from library import Library
from datetime import datetime
import json

def display_menu():
    print("\nLibrary Management System")
    print("1. Add Book")
    print("2. Register Member")
    print("3. Borrow Book")
    print("4. Return Book")
    print("5. List All Books")
    print("6. List All Members")
    print("7. Check Overdue Books")
    print("8. Exit")

def main():
    library = Library()
    
    while True:
        display_menu()
        choice = input("Enter your choice (1-8): ")
        
        if choice == '1':
            title = input("Enter book title: ")
            author = input("Enter author: ")
            book_no = input("Enter book number: ")
            copies = int(input("Enter number of copies: "))
            if library.add_book(title, author, book_no, copies):
                print("Book added successfully!")
            else:
                print("Book with this ISBN already exists.")
                
        elif choice == '2':
            name = input("Enter member name: ")
            email = input("Enter email: ")
            member_id = input("Enter member ID: ")
            if library.register_member(name, email, member_id):
                print("Member registered successfully!")
            else:
                print("Member with this ID already exists.")
                
        elif choice == '3':
            book_no = input("Enter book no. of book to borrow: ")
            member_id = input("Enter your member ID: ")
            due_date = library.borrow_book(book_no, member_id)
            if due_date:
                print(f"Book borrowed successfully! Due date: {due_date.strftime('%Y-%m-%d')}")
            else:
                print("Could not borrow book. Check availability or your membership.")
                
        elif choice == '4':
            book_no = input("Enter book no of book to return: ")
            member_id = input("Enter your member ID: ")
            if library.return_book(book_no, member_id):
                print("Book returned successfully!")
            else:
                print("Return failed. Check book number and member ID.")
                
        elif choice == '5':
            print("\nAll Books:")
            for isbn, book in library.books.items():
                print(f"Book no: {book_no}, Title: {book.title}, Author: {book.author}")
                print(f"Available: {book.available_copies}/{book.total_copies}")
                
        elif choice == '6':
            print("\nAll Members:")
            for member_id, member in library.members.items():
                print(f"ID: {member_id}, Name: {member.name}, Email: {member.email}")
                print(f"Borrowed Books: {len(member.borrowed_books)}")
                
        elif choice == '7':
            overdue = library.get_overdue_books()
            if overdue:
                print("\nOverdue Books:")
                for book in overdue:
                    print(f"Title: {book['title']}, Borrowed by: {book['member_name']}")
                    print(f"Due Date: {book['due_date'].strftime('%Y-%m-%d')}, Days Overdue: {book['days_overdue']}")
            else:
                print("No overdue books.")
                
        elif choice == '8':
            print("Exiting the system. Goodbye!")
            break
            
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()