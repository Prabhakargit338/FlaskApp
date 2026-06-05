from flask import Flask, jsonify, request
app = Flask(__name__)

books = [
  {'id':1, 'title':'1984', 'author':'George Orwell', 'available': True, 'isbn' :'123456789'},
  {'id':2, 'title':'To kill a mockingbird', 'author':'Harpenter', 'available': True, 'isbn' :'234567'}
]

# GET method
# Reading and displaying all the books .
@app.route('/api/books',methods=['GET'])
def get_books():
  return jsonify({'books':books})


# Get method : to know specific book details
# Reading a specfic book.
@app.route('/api/books/<int:bookid>', methods =["GET"])
def get_book(bookid):
  book = next((b for b in books if b['id'] == bookid), None)
  if book is None:
    return jsonify({'Error': 'Book  not found'}), 404
  return jsonify(book)


# Post Method
# Add new book 
@app.route('/api/books', methods = ['POST'])
def add_books():
  new_book = request.json
  if 'title' not in  new_book or 'author' not in new_book or 'isbn' not in new_book:
    return  jsonify({"Error" : 'invalid book'}), 400
  new_book['id'] = books[-1]['id'] + 1 if books else 1
  new_book['available'] = True
  books.append(new_book)
  return jsonify(new_book), 201


# PUT method : update existing book
@app.route('/api/books/update/<int:bookid>', methods = ['PUT'])
def update_book(bookid):
  updated_data = request.json
  book = next((b for b in books if b['id'] == bookid), None)
  if book is None:
    return jsonify({'error':'Book not found '}), 404
  book.update(updated_data)
  return jsonify(book)


# DELETE method : deleting existing book.
@app.route('/api/books/delete/<int:bookid>', methods = ['DELETE'])
def delete_book(bookid):
  global books
  books = [b for b in books if b['id'] != bookid]
  return jsonify({'result':'Book is deleted'}), 200


if __name__ == '__main__': # these two lines >> don't start the server when the file(app.py) is imported.
  app.run(debug=True)
  