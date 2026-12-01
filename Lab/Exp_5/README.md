---
layout: default
title: Experiment 5 — JavaScript Fundamentals
permalink: /Lab/Exp_5/
---



# Experiment 5 — JavaScript Fundamentals

**SAP ID:** 590014609

**Course:** Backend Development

---

## 🎯 Aim & Objectives

### Aim
To understand JavaScript fundamentals used in backend development, including arrays, objects, functions, strings, and basic data manipulation.

### Key Objectives
1. Create and modify arrays and objects.
2. Define and call reusable JavaScript functions.
3. Apply string methods and array methods.
4. Implement basic create, read, and update operations.
5. Build a simple in-memory library data structure.

---

## 📚 Theoretical Background

JavaScript arrays store ordered collections, while objects store related key-value data. Functions package reusable logic, and methods such as `push()`, `find()`, `map()`, and `filter()` make it possible to process application data. These concepts form the foundation of Node.js and Express applications.

This experiment demonstrates core JavaScript concepts used in backend development: arrays, objects, functions, strings, collection operations, and a simple library data structure.

## Files

- `script.js` — demonstrates arrays, objects, and functions.
- `script2.js` — demonstrates string methods and add/read/update operations for arrays and objects.
- `library.js` — implements a small in-memory library with functions to add and find books.

## Run the examples

The files are standalone JavaScript programs. Run them with Node.js from this directory:

```bash
node script.js
node script2.js
node library.js
```

This experiment does not start a web server and does not use `localhost:5000`. The results appear in the terminal.

The output is printed in the terminal and includes the results of each operation.

## Concepts covered

- Array creation and `push()`.
- Object properties and property updates.
- Function declarations and template strings.
- String methods such as `toUpperCase()`, `toLowerCase()`, and `split()`.
- Searching arrays with `find()`.
- Basic create, read, and update operations on JavaScript data structures.

---

## 💻 Practice Tasks

1. Demonstrate array creation and insertion with `push()`.
2. Create a student object and access its properties.
3. Define a greeting function using a template string.
4. Apply string transformations and split text into words.
5. Add, read, and update values in arrays and objects.
6. Add books to a library and search for a matching title.

---

## 📌 Conclusion

This experiment establishes the JavaScript data-handling skills required for building backend services and working with request, response, and database data.


## How to Make (Step by Step)

1. Create the project folder and the files listed in this README.
2. Add the required HTML, CSS, JavaScript, server, database, or data logic.
3. Connect the files and implement the features described above.
4. Test each feature locally and correct any errors.

## Steps to Run

1. Open a terminal in this experiment folder.
2. Install the required dependencies, if any.
3. Start the local server or open the HTML file as described above.
4. Open the displayed local URL in a browser and test the application.

## 💡 Code Snippet

```js
const library = [];
function addBook(title, author) { library.push({ title, author }); }
function findBook(title) { return library.find(book => book.title === title); }
addBook('The Alchemist', 'Paulo Coelho');
console.log(findBook('The Alchemist'));
```

<p style="text-align:center; margin-top:32px;"><a href="./README.pdf" download="README.pdf" style="display:inline-block; padding:18px 32px; border:2px solid #9aa7b2; border-radius:10px; background:#ffffff; color:#1f2937; font-size:24px; text-decoration:none;">PDF</a></p>

