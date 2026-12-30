# 🌸 Zehnak (ذهنک)

**Zehnak** is an educational game project designed to provide a fun, friendly, and accessible learning experience for children.

## 🎯 Project Goals

- Encourage learning through interactive games.
- Provide simple instructions and visual guidance.
- Support different learning needs.
- Create a positive and low-pressure gaming environment.

## 🎮 Games

The project includes four planned educational games:

1. **Find the Objects** – Find specific objects in a picture.
2. **Recognize Emotions** – Learn to recognize different emotions.
3. **Picture-Word Matching** – Match pictures with their related words.
4. **Puzzle Game** – Complete simple picture puzzles.

*Currently, Find the Objects is implemented. The other games are planned for future development.*

## 👨‍👩‍👧 Parent Dashboard

The project includes a parent dashboard designed to display gameplay information, including:

- Game scores
- Number of attempts
- Number of mistakes
- Completed levels
- Time spent playing

The dashboard is protected by a parent login.

## 🛠️ Technologies

- Python
- Flask
- HTML
- CSS
- SQLite

## 🚀 How to Run

1. Install Python.
2. Install Flask:

   ```bash
   pip install flask
   ```

3. Open the project folder in the terminal.
4. Run the application:

   ```bash
   py app.py
   ```

5. Open this address in your browser:

   ```text
   http://127.0.0.1:5000
   ```

## 📁 Project Structure

```text
children_game/
├── app.py
├── database.py
├── check_database.py
├── templates/
│   ├── index.html
│   ├── find_objects.html
│   ├── parent_dashboard.html
│   └── parent_login.html
└── static/
    ├── style.css
    └── playroom.png
```

## 🌱 Future Improvements

- Implement the remaining three games.
- Improve accessibility and visual guidance.
- Expand gameplay progress reports.
- Improve the overall user interface.

---

**Project Name:** Zehnak (ذهنک)