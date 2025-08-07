import json
from datetime import datetime, timedelta
import os

class Book:
    def __init__(self, title, author, isbn, total_copies):
        self.title = title
        self.author = author
        self.isbn = isbn
        self.total_copies = total_copies
        self.available_copies = total_copies
        self.borrowed_by = {}  

    def to_dict(self):
        return {
            'title': self.title,
            'author': self.author,
            'isbn': self.isbn,
            'total_copies': self.total_copies,
            'available_copies': self.available_copies,
            'borrowed_by': {k: v.isoformat() for k, v in self.borrowed_by.items()}
        }

    @classmethod
    def from_dict(cls, data):
        book = cls(data['title'], data['author'], data['isbn'], data['total_copies'])
        book.available_copies = data['available_copies']
        book.borrowed_by = {k: datetime.fromisoformat(v) for k, v in data['borrowed_by'].items()}
        return book

    def borrow(self, member_id, days=14):
        if self.available_copies > 0:
            self.available_copies -= 1
            due_date = datetime.now() + timedelta(days=days)
            self.borrowed_by[member_id] = due_date
            return due_date
        return None

    def return_book(self, member_id):
        if member_id in self.borrowed_by:
            self.available_copies += 1
            del self.borrowed_by[member_id]
            return True
        return False


class Member:
    def __init__(self, name, email, member_id):
        self.name = name
        self.email = email
        self.member_id = member_id
        self.borrowed_books = []  
    def to_dict(self):
        return {
            'name': self.name,
            'email': self.email,
            'member_id': self.member_id,
            'borrowed_books': self.borrowed_books
        }

    @classmethod
    def from_dict(cls, data):
        member = cls(data['name'], data['email'], data['member_id'])
        member.borrowed_books = data['borrowed_books']
        return member


class Library:
    DATA_FILE = 'library_data.json'
    
    def __init__(self):
        self.books = {}  
        self.members = {}  
        self.load_data()

    def save_data(self):
        data = {
            'books': {isbn: book.to_dict() for isbn, book in self.books.items()},
            'members': {mid: member.to_dict() for mid, member in self.members.items()}
        }
        with open(self.DATA_FILE, 'w') as f:
            json.dump(data, f, indent=4)

    def load_data(self):
        if os.path.exists(self.DATA_FILE):
            with open(self.DATA_FILE, 'r') as f:
                data = json.load(f)
                self.books = {isbn: Book.from_dict(book_data) for isbn, book_data in data.get('books', {}).items()}
                self.members = {mid: Member.from_dict(member_data) for mid, member_data in data.get('members', {}).items()}

    def add_book(self, title, author, isbn, total_copies=1):
        if isbn not in self.books:
            self.books[isbn] = Book(title, author, isbn, total_copies)
            self.save_data()
            return True
        return False

    def register_member(self, name, email, member_id):
        if member_id not in self.members:
            self.members[member_id] = Member(name, email, member_id)
            self.save_data()
            return True
        return False

    def borrow_book(self, isbn, member_id, days=14):
        if isbn in self.books and member_id in self.members:
            book = self.books[isbn]
            member = self.members[member_id]
            
            due_date = book.borrow(member_id, days)
            if due_date:
                member.borrowed_books.append(isbn)
                self.save_data()
                return due_date
        return None

    def return_book(self, isbn, member_id):
        if isbn in self.books and member_id in self.members:
            book = self.books[isbn]
            member = self.members[member_id]
            
            if book.return_book(member_id):
                if isbn in member.borrowed_books:
                    member.borrowed_books.remove(isbn)
                self.save_data()
                return True
        return False

    def get_overdue_books(self):
        overdue = []
        today = datetime.now()
        for isbn, book in self.books.items():
            for member_id, due_date in book.borrowed_by.items():
                if due_date < today:
                    overdue.append({
                        'isbn': isbn,
                        'title': book.title,
                        'member_id': member_id,
                        'member_name': self.members[member_id].name,
                        'due_date': due_date,
                        'days_overdue': (today - due_date).days
                    })
        return overdue