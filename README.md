Anime Class (Python OOP)

A beginner-friendly Python project that demonstrates the fundamentals of Object-Oriented Programming (OOP) by creating and managing an anime object.



📌 Overview

This project introduces the concept of classes and objects in Python.

An `Anime` class is created with attributes for the anime title and episode count. The program demonstrates how to:

* Create objects from a class
* Store data in object attributes
* Define methods
* Modify object data
* Access object information



Features

* 🎌 Create an anime object
* 📝 Store anime title
* 📺 Store episode count
* ➕ Increase episode count
* 📋 Display anime information
* 🧱 Practice basic OOP concepts



Technologies Used

* Python 3
* Object-Oriented Programming (OOP)

---

How to Run

1. Clone the repository

```bash id="oop1"
git clone https://github.com/Abdurrahman-byte/anime-oop-project.git
```

2. Navigate into the project folder

```bash id="oop2"
cd anime-oop-project
```

3. Run the program

```bash id="oop3"
python main.py
```



Project Structure

```text id="oop4"
anime-oop-project/
│
├── main.py
└── README.md
```



Example Output

```text id="oop5"
Title: Naruto
Episodes: 221

221
```

The program starts with Naruto having 220 episodes, adds one episode using the `add_episodes()` method, and then displays the updated information.



Concepts Practiced

This project helped reinforce:

* Classes and Objects
* The `__init__()` constructor
* Instance attributes
* Instance methods
* The `self` keyword
* Object creation
* Data encapsulation
* Modifying object state



Class Breakdown

Anime Class

Attributes

| Attribute  | Description        |
| ---------- | ------------------ |
| `title`    | Name of the anime  |
| `episodes` | Number of episodes |

#### Methods

| Method           | Description                  |
| ---------------- | ---------------------------- |
| `show_info()`    | Displays anime information   |
| `add_episodes()` | Increases episode count by 1 |



Future Improvements

* 🎯 Track anime status (Watching, Completed, Dropped)
* ⭐ Add anime ratings
* 📚 Store multiple anime objects
* 💾 Save anime data to JSON
* 🔍 Search for anime by title
* 🖼️ Build a GUI version with Tkinter
* 📊 Display anime statistics



Known Limitations

* Supports only one anime object
* Data is not saved after the program ends
* No user input functionality
* No anime collection management



Author

Abdurrahman

Python Developer | Aspiring AI/ML Engineer



Project Goal

This project was built to learn the fundamentals of Object-Oriented Programming in Python. It demonstrates how classes, objects, attributes, and methods work together to model real-world data and behavior.
