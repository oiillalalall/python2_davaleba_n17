from django.shortcuts import render
from .models import Book, Author


#1
def book(request):
    books = Book.objects.all()

    for book in books:
        print(book.title, book.author.first_name, book.author.last_name) #da ა.შ

#ratom iqneba es kodi cudi
#imitom iqneba rom django zedmet sql motxovnebs agzavnis monacemta bazashi rac cudia perforamcistvis
#rac ufro meti wignia bazashi mit ufro met motxovnas gaagzavnis
#amitom es kodi ar vargia buuuuu

#2
def bookk(request):
    bookss = Book.objects.select_related('author').all()

    for bookk in bookss:
        print(bookk.title, bookk.author.first_name, bookk.author.last_name)


def bookkk(request):
    booksss = Book.objects.prefetch_related('genre').all()

    for bookkk in booksss:
        for genre in bookkk.genre.all():
            print(genre.genre)

#karoche aq ra xdeba exla
#select_related-s gamovikenebt autoristvis imitom rom many to one kavshiri gvaqvs
#prefetch_related-s gamovikenebt genristvis imitom rom many to many kavshiri gvaqvs

#3
def author_books(request):
    author = Author.objects.get(id=1)

    books = author.books.all()

    for book in books:
        print(book.title)









