# Flashcard Learning App

A Python-based flashcard application designed for students and teachers. The app allows questions and answers to be defined in CSV files, making it adaptable to any subject or curriculum.

## Overview

This project provides a simple, interactive flashcard system that helps students revise key concepts using active recall. Teachers or students can create their own flashcard datasets by editing CSV files, enabling the app to be reused across different subjects such as languages, computer science, science, or humanities.

The application tracks which cards are known and focuses future sessions on content that still needs practice.

## Technologies Used

- **Python** – Core application logic
- **Tkinter** – Graphical user interface (GUI)
- **CSV Files** – Question and answer storage
- **Pandas** – Data handling and persistence
- **Randomisation** – Dynamic flashcard selection
- **File I/O** – Progress tracking and dataset updates

## Main Features

- Flashcards loaded dynamically from CSV files
- Supports any subject through custom question–answer datasets
- Graphical user interface built with Tkinter
- Automatically tracks learned and unlearned cards
- Persists progress between sessions using CSV storage
- Randomised card selection to encourage active recall


## How It Works

1. Flashcards are loaded from a CSV file containing questions and answers.
2. A random card is displayed to the user.
3. The card automatically flips after a short delay.
4. The user marks whether they know the answer.
5. Known cards are removed from the learning pool.
6. Remaining cards are saved for future revision sessions.


