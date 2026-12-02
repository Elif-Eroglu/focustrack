from fastapi.testclient import TestClient   # (sahte istek atan test aracı)
from server import app                      # (test edeceğimiz uygulama)

client = TestClient(app)                     # (app'e istek atabilen test istemcisi)


def test_ana_sayfa():                        # (adı test_ ile başladığı için pytest bunu bulur)
    response = client.get("/")               # (ana adrese GET isteği at, cevabı response'a koy)

    assert response.status_code == 200       # (cevap kodu 200, yani "başarılı" olmalı)
    assert response.json() == {"message": "FocusTrack API çalışıyor"}   # (dönen mesaj bu olmalı)