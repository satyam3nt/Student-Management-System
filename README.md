# 🎓 Student Management System (Python)

A simple **console-based Student Management System** built using Python.
This project helps manage student records such as name, roll number, and marks using basic Python concepts like lists, dictionaries, loops, and conditional statements.

---

## 🚀 Features

* ➕ Add new student data
* 📋 View all student records
* 🔍 Search for a specific student
* ❌ Delete student data
* 🔁 Continuous program execution with user choice

---

## 🛠️ Technologies Used

* Python (Core Concepts)

  * Lists
  * Dictionaries
  * Loops (`while`, `for`)
  * Conditional Statements (`if-elif`)
  * User Input Handling

---

## 📂 Project Structure

```
student-management-system/
│
├── main.py   # Main Python file
└── README.md # Project documentation
```

---

## ▶️ How to Run Locally

Follow these steps to run the project on your system:

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/your-username/student-management-system.git
```

### 2️⃣ Navigate to Project Folder

```bash
cd student-management-system
```

### 3️⃣ Run the Program

```bash
python main.py
```

---

## 📌 Requirements

* Python 3.x installed on your system
* Basic knowledge of terminal/command prompt

---

## 💡 Notes

* Make sure Python is added to PATH
* If `python` command doesn't work, try:

```bash
python3 main.py
```

```

---

## 🧠 How It Works

* All student data is stored in a list called `students`
* Each student is stored as a dictionary:

```python
{
    "name": "Satyam",
    "Roll_No": 1,
    "Marks": [80, 75, 90, 85, 88]
}
```

* User selects operations using menu options (A–E)

---

## ⚡ Sample Menu

```
A - Add Student  
B - Show All Students  
C - Show Custom Student  
D - Delete Student  
E - Exit
```

---

## ⚠️ Limitations

* Data is **not stored permanently** (no database/file storage)
* Duplicate student names are allowed (may cause deletion/search issues)
* No input validation for incorrect formats

---

## 🔮 Future Improvements

* 💾 Add file/database storage (JSON / SQLite)
* 🔐 Add login system
* 📊 Calculate total, percentage, and grade
* 🧾 Improve UI (GUI using Tkinter or Web using Flask)
* 🧠 Add search by Roll Number instead of name

---

## 🙌 Contribution

Feel free to improve this project by adding new features or optimizing the code.

---

## 📌 Author

**Satyam**
Beginner Python Developer 🚀

---

## ⭐ Support

If you like this project, consider giving it a ⭐ on GitHub!
