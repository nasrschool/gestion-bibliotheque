import pytest
from bibliotheque.catalogue import Bibliotheque
from bibliotheque.livre import Livre

@pytest.fixture
def livre():
  return Livre("978-2-07-036002-4", "L'Étranger", "Albert Camus")

@pytest.fixture
def biblio():
  b = Bibliotheque()
  b.ajouter(Livre("978-2-07-040850-4", "Le Petit Prince", "Antoine de Saint-Exupéry"))
  b.ajouter(Livre("978-2-07-036002-4", "L'Étranger", "Albert Camus"))
  b.ajouter(Livre("978-2-07-036822-8", "La Peste", "Albert Camus"))
  return b