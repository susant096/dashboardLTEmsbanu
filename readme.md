PETUNJUK 
python -m venv venv
pip install -r requirements.txt

MENJALANKAN VENV
venv\Scripts\activate


CARA MIGRASI
Inisialisasi migration -> flask db init
Buat file migrasi baru -> flask db migrate -m "create nama table"
menjalakan mugrasi -> flask db upgrade
rollback migrasi -> flask db downgrade


UPDATE PAKET
pip freeze > requirements.txt --> untuk update packet baru