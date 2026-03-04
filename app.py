from flask import Flask, render_template,request
import pickle
import numpy as np
import pandas as pd

app = Flask(__name__)

top_50_books = pickle.load(open(r"model/top_50_books.pkl", 'rb'))
pt=pickle.load(open(r"model/pt.pkl", 'rb'))
similarity_score=pickle.load(open(r"model/similarity_score.pkl", 'rb'))
books_ratings=pickle.load(open(r"model/books_ratings.pkl", 'rb'))

@app.route('/')
def home():
    books = top_50_books.to_dict('records')
    return render_template('index.html',books=books)

@app.route('/recommend')
def recommend_ui():
    books_list=pickle.load(open(r'model/books_list.pkl', 'rb'))
    return render_template('recommend.html',books_list=books_list)

@app.route('/recommend_books',methods=['POST'])
def recommend():
    book=request.form.get('book_name')
    book = book.strip()
    print(type(pt))
    print(type(similarity_score))
    print(type(books_ratings))
    print(book)
    idx = np.where(pt.index == book)[0][0]

    similar_items = sorted(
        list(enumerate(similarity_score[idx])),
        key=lambda x: x[1],
        reverse=True
    )[1:11]

    Book_Title=[]
    Book_Author=[]
    Year_Of_Publication=[]
    Image_URL_L=[]
    for i in similar_items:
        temp_df = books_ratings[
            books_ratings['Book-Title'] == pt.index[i[0]]
        ].drop_duplicates('Book-Title')

        Book_Title.append(temp_df['Book-Title'].values[0])
        Book_Author.append(temp_df['Book-Author'].values[0])
        Year_Of_Publication.append(temp_df['Year-Of-Publication'].values[0])
        Image_URL_L.append(temp_df['Image-URL-L'].values[0])
    data = pd.DataFrame({
        'Book-Title': Book_Title,
        'Book-Author': Book_Author,
        'Year-Of-Publication': Year_Of_Publication,
        'Image-URL-L': Image_URL_L
    })
    print(data)
    books_list=pickle.load(open(r'model/books_list.pkl', 'rb'))
    return render_template('recommend.html',recommendations=data.to_dict('records'),books_list=books_list,flag=True,selected_book=book)




if __name__ == "__main__":
    app.run(debug=True)