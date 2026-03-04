# IntelliShelf

IntelliShelf is a full‑stack book recommendation system that combines data
processing, machine learning, and a clean frontend to help readers discover
new titles. It analyses user ratings and book metadata to surface relevant
suggestions through both popularity‑based and collaborative filtering methods.

![Homepage Screenshot](assets/home.png)
![Top50](assets/top50.png)
![Recommendation](assets/Recommendation.png)
![](assets/Recommendation2.png)

## Features

- **Top 50 Books** – curated list based on average rating and number of votes
- **Personalized Recommendations** – plug in a book and receive similar titles
  using cosine similarity over user ratings
- **Interactive UI** – responsive design with search dropdowns and card grid
- **Pickle‑backed persistence** – precomputed data objects are stored with
  `pickle` and served by a Flask backend



## Recommendation Algorithm

**Collaborative Filtering with Cosine Similarity**

The system computes book-to-book similarity using cosine similarity on a 
user-rating matrix. When a user selects a book, the algorithm returns the 
top 10 most similar titles based on shared user ratings patterns. This 
approach assumes that books rated similarly by users are likely to appeal 
to the same audience.

- **Matrix**: User × Book ratings (sparse matrix)
- **Similarity Metric**: Cosine similarity in high-dimensional rating space
- **Recommendation**: Top-K nearest neighbors (K=10)

## Getting Started

1. Clone the repository.
2. Create and activate a Python environment (`venv`, `conda`, etc.).
3. Install dependencies: `pip install -r requirements.txt`.
4. Run `python data_preprocessing.ipynb` or the equivalent script to generate
   `*.pkl` files.
5. Start the server:

   ```bash
   python app.py
   ```

6. Open `http://localhost:5000` in your browser.

## Project Structure

```
Book Recommendation System/
  ├── app.py                      # Flask application with routes
  ├── README.md                   # Project documentation
  ├── requirements.txt            # Python dependencies
  ├── data_preprocessing.ipynb    # Data cleaning & model building
  │
  ├── assets/                     # Project screenshots & images
  │   ├── home.png               # Homepage screenshot
  │   ├── top50.png              # Top 50 books section
  │   ├── Recommendation.png      # Recommendation results
  │   └── Recommendation2.png     # Additional recommendation view
  │
  ├── templates/                  # HTML templates
  │   ├── index.html             # Home page
  │   └── recommend.html         # Recommendation page
  │
  ├── static/                     # CSS & JavaScript assets
  │   ├── css/
  │   │   └── style.css          # Main stylesheet
  │   └── js/
  │       └── script.js          # Frontend JavaScript
  
  (model/   and   data/    folders must be created when you are runnin g the project locally)

  These file will be generated when all the cells in the ipynb file are executed

  ├── model/                         # Pickled data objects
  │   ├── top_50_books.pkl
  │   ├── pt.pkl
  │   ├── similarity_score.pkl
  │   ├── books_list.pkl
  │   ├── books_ratings.pkl
  │   └── ...
  

  These files are available on the kaggle ust download and save in data folder as the name given below
  └── data/                       # Raw CSV files
      ├── Books.csv
      ├── Ratings.csv
      └── Users.csv
```

## License

This project is provided for educational use. Feel free to modify and
experiment with the code.
