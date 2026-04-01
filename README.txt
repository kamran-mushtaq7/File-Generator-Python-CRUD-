-- 📁 Python File Generator (CRUD)

A simple and efficient Python-based application that allows users to Create, Read, Update, and Delete (CRUD) files. This project is ideal for learning file handling, basic data management, and implementing CRUD operations using Python.


## 🚀 Features

* 📄 **Create Files** – Generate new files with custom content
* 📖 **Read Files** – View the contents of existing files
* ✏️ **Update Files** – Modify or overwrite file content
* 🗑️ **Delete Files** – Remove files from the system
* 🔍 Simple and user-friendly interface (CLI-based)
* ⚡ Lightweight and fast execution

---

## 🛠️ Technologies Used

* **Python 3
* Built-in modules:

  * `os`
  * `sys` (optional)

---

## 📂 Project Structure

```
file-generator/
│
├── main.py            # Main application file
└── README.md          # Project documentation
```


## ▶️ Usage

After running the program, you will see a menu like:

```
1. Create File
2. Read File
3. Update File
4. Delete File
5. Exit
```

### Example Workflow

* Select **1** → Enter file name → Add content → File created
* Select **2** → Enter file name → Content displayed
* Select **3** → Modify file content
* Select **4** → Delete file

---

## 📌 Example Code Snippet

```python
# Create File
def create_file(filename, content):
    with open(filename, 'w') as file:
        file.write(content)
    print("File created successfully!")
```

---

## 🎯 Learning Objectives

* Understand file handling in Python
* Implement CRUD operations
* Work with user input and CLI programs
* Improve logical thinking and program structure

---

## ⚠️ Limitations

* CLI-based (no GUI)
* No database integration
* Basic error handling (can be improved)

---

## 🔮 Future Improvements

* Add GUI using Tkinter or PyQt
* Implement database (SQLite/MySQL)
* Add file search and filtering
* Improve error handling and validation

---

## 🤝 Contributing

Contributions are welcome! Feel free to fork the repository and submit a pull request.

---
