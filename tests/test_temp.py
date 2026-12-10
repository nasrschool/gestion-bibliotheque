def test_rechercher_par_isbn_trouve(biblio):
  assert biblio.rechercher_par_isbn("978-2-07-036822-8").titre == "La Peste"