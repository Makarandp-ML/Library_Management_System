import tkinter as tk
from tkinter import ttk, messagebox

from database import (
    add_book,
    get_books,
    update_book,
    delete_book,
    search_books
)


class LibraryManagementSystem:
    def add_book_gui(self):

        title = self.title_entry.get().strip()
        author = self.author_entry.get().strip()
        isbn = self.isbn_entry.get().strip()
        category = self.category_entry.get().strip()
        status = self.status_box.get()

        if not title or not author or not isbn or not category:
            messagebox.showerror(
                "Error",
                "All fields are required."
            )
            return

        success = add_book(
            title,
            author,
            isbn,
            category,
            status
        )

        if success:

            messagebox.showinfo(
                "Success",
                "Book added successfully."
            )

            self.load_books()
            self.clear_fields()

        else:

            messagebox.showerror(
                "Error",
                "ISBN already exists."
            )

    def update_book_gui(self):
        print("Selected ID =", self.selected_id)
        if self.selected_id is None:
            messagebox.showwarning(
                "Warning",
                "Please select a book first."
            )
            return

        update_book(
            self.selected_id,
            self.title_entry.get().strip(),
            self.author_entry.get().strip(),
            self.isbn_entry.get().strip(),
            self.category_entry.get().strip(),
            self.status_box.get()
        )

        messagebox.showinfo(
            "Success",
            "Book updated successfully."
        )

        self.load_books()
        self.clear_fields()
        pass

    def delete_book_gui(self):

        if self.selected_id is None:
            messagebox.showwarning(
                "Warning",
                "Please select a book first."
            )
            return

        confirm = messagebox.askyesno(
            "Delete",
            "Are you sure you want to delete this book?"
        )

        if confirm:

            delete_book(self.selected_id)

            messagebox.showinfo(
                "Success",
                "Book deleted successfully."
            )

            self.load_books()
            self.clear_fields()
        pass

    def issue_book(self):
        print("Selected ID =", self.selected_id)
        if self.selected_id is None:
            messagebox.showwarning(
                "Warning",
                "Please select a book."
            )
            return

        if self.status_box.get() == "Issued":
            messagebox.showinfo(
                "Info",
                "Book is already issued."
            )
            return

        update_book(
            self.selected_id,
            self.title_entry.get().strip(),
            self.author_entry.get().strip(),
            self.isbn_entry.get().strip(),
            self.category_entry.get().strip(),
            "Issued"
        )

        self.load_books()
        self.clear_fields()

        messagebox.showinfo(
            "Success",
            "Book issued successfully."
        )
        pass

    def return_book(self):
        print("Selected ID =", self.selected_id)
        if self.selected_id is None:
            messagebox.showwarning(
                "Warning",
                "Please select a book."
            )
            return

        if self.status_box.get() == "Available":
            messagebox.showinfo(
                "Info",
                "Book is already available."
            )
            return

        update_book(
            self.selected_id,
            self.title_entry.get().strip(),
            self.author_entry.get().strip(),
            self.isbn_entry.get().strip(),
            self.category_entry.get().strip(),
            "Available"
        )

        self.load_books()
        self.clear_fields()

        messagebox.showinfo(
            "Success",
            "Book returned successfully."
        )
        pass

    def clear_fields(self):


        self.title_entry.delete(0, tk.END)
        self.author_entry.delete(0, tk.END)
        self.isbn_entry.delete(0, tk.END)
        self.category_entry.delete(0, tk.END)

        self.status_box.current(0)

        self.selected_id = None

    def select_book(self, event):

        selected = self.book_table.focus()

        if not selected:
            return

        values = self.book_table.item(selected, "values")

        if not values:
            return

        # Save selected ID
        self.selected_id = int(values[0])

        # Clear fields
        self.clear_fields()

        # Set ID again because clear_fields() resets it
        self.selected_id = int(values[0])

        # Fill entries
        self.title_entry.insert(0, values[1])
        self.author_entry.insert(0, values[2])
        self.isbn_entry.insert(0, values[3])
        self.category_entry.insert(0, values[4])

        if values[5] == "Available":
            self.status_box.current(0)
        else:
            self.status_box.current(1)

        print("Selected ID =", self.selected_id)

    def search_book_gui(self):

        keyword = self.search_entry.get().strip()

        books = search_books(keyword)

        for row in self.book_table.get_children():
            self.book_table.delete(row)

        for book in books:
            self.book_table.insert(
                "",
                tk.END,
                values=book
            )

        self.status_label.config(
                text=f"📚 Books Found : {len(books)}"
            )
        pass

    def load_books(self):

    # Clear table
        for row in self.book_table.get_children():
            self.book_table.delete(row)

        # Get books from database
        books = get_books()

        # Insert into table
        for book in books:
            self.book_table.insert("", tk.END, values=book)

        # Update status label
        self.status_label.config(
            text=f"📚 Total Books : {len(books)}"
        )
        def clear_fields(self):

            self.title_entry.delete(0, tk.END)
            self.author_entry.delete(0, tk.END)
            self.isbn_entry.delete(0, tk.END)
            self.category_entry.delete(0, tk.END)

            self.status_box.current(0)

            self.selected_id = None  
    def __init__(self):

        self.root = tk.Tk()

        self.root.title("Library Management System")
        self.root.geometry("1150x720")
        self.root.resizable(False, False)

        self.selected_id = None

        self.create_widgets()
        self.load_books()

    def create_widgets(self):

        title = tk.Label(
            self.root,
            text="Library Management System",
            font=("Arial",22,"bold"),
            fg="#1565C0"
        )

        title.pack(pady=10)

        form = tk.LabelFrame(
            self.root,
            text="Book Details",
            font=("Arial",11,"bold"),
            padx=15,
            pady=10
        )

        form.pack(fill="x", padx=20)

        # Title
        tk.Label(form,text="Title").grid(row=0,column=0,padx=10,pady=5)
        self.title_entry = tk.Entry(form,width=30)
        self.title_entry.grid(row=0,column=1)

        # Author
        tk.Label(form,text="Author").grid(row=0,column=2,padx=10,pady=5)
        self.author_entry = tk.Entry(form,width=30)
        self.author_entry.grid(row=0,column=3)

        # ISBN
        tk.Label(form,text="ISBN").grid(row=1,column=0,padx=10,pady=5)
        self.isbn_entry = tk.Entry(form,width=30)
        self.isbn_entry.grid(row=1,column=1)

        # Category
        tk.Label(form,text="Category").grid(row=1,column=2,padx=10,pady=5)
        self.category_entry = tk.Entry(form,width=30)
        self.category_entry.grid(row=1,column=3)

        # Status
        tk.Label(form,text="Status").grid(row=2,column=0,padx=10,pady=5)

        self.status_box = ttk.Combobox(
            form,
            values=["Available","Issued"],
            state="readonly",
            width=27
        )

        self.status_box.grid(row=2,column=1)
        self.status_box.current(0)
        # -------------------------
        # Buttons
        # -------------------------

        button_frame = tk.Frame(self.root)
        button_frame.pack(pady=10)

        tk.Button(
            button_frame,
            text="Add Book",
            width=15,
            bg="#4CAF50",
            fg="white",
            command=self.add_book_gui
        ).grid(row=0, column=0, padx=5)

        tk.Button(
            button_frame,
            text="Update",
            width=15,
            bg="#2196F3",
            fg="white",
            command=self.update_book_gui
        ).grid(row=0, column=1, padx=5)

        tk.Button(
            button_frame,
            text="Delete",
            width=15,
            bg="#F44336",
            fg="white",
            command=self.delete_book_gui
        ).grid(row=0, column=2, padx=5)

        tk.Button(
            button_frame,
            text="Issue",
            width=15,
            bg="#FF9800",
            fg="white",
            command=self.issue_book
        ).grid(row=0, column=3, padx=5)

        tk.Button(
            button_frame,
            text="Return",
            width=15,
            bg="#009688",
            fg="white",
            command=self.return_book
        ).grid(row=0, column=4, padx=5)

        tk.Button(
            button_frame,
            text="Clear",
            width=15,
            command=self.clear_fields
        ).grid(row=0, column=5, padx=5)
        
        # -------------------------
        # Search
        # -------------------------

        search_frame = tk.Frame(self.root)
        search_frame.pack(pady=10)

        tk.Label(
            search_frame,
            text="Search Book:"
        ).pack(side=tk.LEFT)

        self.search_entry = tk.Entry(
            search_frame,
            width=35
        )

        self.search_entry.pack(
            side=tk.LEFT,
            padx=10
        )

        tk.Button(
            search_frame,
            text="Search",
            command=self.search_book_gui
        ).pack(side=tk.LEFT)

        tk.Button(
            search_frame,
            text="Show All",
            command=self.load_books
        ).pack(side=tk.LEFT, padx=10)
        
        footer = tk.Label(
            self.root,
            text="Developed by Makarand Patil",
            font=("Arial",9),
            fg="gray"
        )

        footer.pack(pady=5)
        # -------------------------
        # Book Table
        # -------------------------

        columns = (
            "ID",
            "Title",
            "Author",
            "ISBN",
            "Category",
            "Status"
        )

        table_frame = tk.Frame(self.root)
        table_frame.pack(fill="both", expand=True, padx=20, pady=10)

        scroll = ttk.Scrollbar(
            table_frame,
            orient="vertical"
        )

        self.book_table = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings",
            yscrollcommand=scroll.set,
            height=15
        )

        scroll.config(
            command=self.book_table.yview
        )

        scroll.pack(side="right", fill="y")
        self.book_table.pack(side="left", fill="both", expand=True)

        for col in columns:
            self.book_table.heading(col, text=col)

        self.book_table.column("ID", width=60)
        self.book_table.column("Title", width=220)
        self.book_table.column("Author", width=180)
        self.book_table.column("ISBN", width=150)
        self.book_table.column("Category", width=170)
        self.book_table.column("Status", width=120)

        self.book_table.bind(
            "<<TreeviewSelect>>",
            self.select_book
        )
        
        self.status_label = tk.Label(
        self.root,
        text="Total Books : 0",
        font=("Arial",11,"bold")
    )

        self.status_label.pack(pady=5)

        self.root.bind("<Return>", lambda e: self.add_book_gui())
        self.root.bind("<Escape>", lambda e: self.clear_fields())
        self.root.bind("<Delete>", lambda e: self.delete_book_gui())
    def run(self):
        self.root.mainloop()