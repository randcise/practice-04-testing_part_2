Here is your **README.md in English**, ready to paste into your project 👇

---

# 📌 Blog API — Integration Testing Project

## 📖 Description

This project implements a simple Blog REST API with full CRUD operations, post filtering, and publishing functionality.

It also includes integration tests using `pytest` and `FastAPI TestClient`.

The project was developed for practicing:

* integration testing
* REST API development
* database handling with SQLite
* CI/CD using GitHub Actions
* TDD approach (Test-Driven Development)

---

## ⚙️ Technologies

* Python 3.13
* FastAPI
* SQLAlchemy
* SQLite
* Pytest
* GitHub Actions (CI/CD)

---

## 📂 Project Structure

```text
practice-04-testing_part_2/
│
├── app/
│   ├── main.py
│   ├── models.py
│   ├── schemas.py
│   ├── database.py
│   ├── crud.py
│
├── tests/
│   ├── test_posts.py
│   ├── test_related_posts.py
│
├── .github/
│   └── workflows/
│       └── test.yml
│
├── requirements.txt
└── README.md
```

---

## 🚀 How to Run the Project

### 1. Create virtual environment

```bash
python -m venv venv
```

### 2. Activate virtual environment

```bash
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

---

## 🧪 Running Tests

```bash
pytest -v
```

Expected result:

```text
16 passed
```

---

## 🔁 CI/CD (GitHub Actions)

This project includes an automated CI pipeline:

* triggered on `push`
* triggered on `pull request`
* installs dependencies
* runs all tests using `pytest`

Workflow file:

```text
.github/workflows/test.yml
```

---

## 📌 API Endpoints

### Create a post

```
POST /posts
```

### Get all posts

```
GET /posts
```

### Get post by ID

```
GET /posts/{id}
```

### Update post

```
PUT /posts/{id}
```

### Delete post

```
DELETE /posts/{id}
```

### Publish post

```
POST /posts/{id}/publish
```

---

## 🧠 Key Features

* isolated tests with database cleanup
* role-based access control (owner/admin)
* filtering by tags and status
* HTTP-level testing without running server
* TDD implementation for `getRelatedPosts` function

---

## ⚠️ Notes

* FastAPI `on_event` deprecation warning does not affect functionality
* Pydantic V2 warnings are harmless and related to version updates

---

## 👨‍💻 Author

Integration Testing & REST API practice project with CI/CD pipeline

---

## ✅ Status

✔ All tests passing
✔ CI/CD configured
✔ API fully functional

