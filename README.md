# NLP Based Python Code Generator

Project Overview

NLP Based Python Code Generator is a simple AI/ML-based project that converts natural language instructions into valid Python code.
The project uses rule-based NLP techniques such as keyword matching and number extraction to understand user intent and generate corresponding Python programs.

This project is developed as part of an AI/ML internship mini assignment to demonstrate:

Basic Natural Language Processing concepts

Logical thinking and problem-solving

Clean and structured Python coding

🎯 Problem Statement

Design a system that:

Accepts a natural language instruction as input

Produces Python code as output

## Example

Input

print numbers from 1 to 5

Output

for i in range(1, 6):
    print(i)

🧠 Approach

Convert user input to lowercase for uniform processing

Apply rule-based NLP using keyword matching

Extract numerical values using regular expressions

Generate Python code dynamically as text

Keep the solution simple, readable, and extendable

No external APIs or machine learning models are used.

🛠️ Technologies Used

Python

Regular Expressions (re module)

Rule-Based NLP

📂 Project Structure
NLP-Based-Python-Code-Generator/
│
├── nl_to_python.py
├── README.md

Features

Converts natural language to Python code

Simple rule-based NLP logic

No external APIs or dependencies

Easy to understand and modify

Internship and academic friendly

Future Enhancements

Support for more commands (sum, factorial, even/odd)

Improved NLP intent handling

Lightweight ML-based intent classification

Web or GUI interface
