# HTTP контракт
GET /api/coworking → 200 {"items":[]}.
POST /api/coworking → 201 {"message":"Інтервал додано: T19 (Зала A)."}.
PUT /api/coworking/{id} → 200 {"message":"Інтервал змінено."}.
DELETE /api/coworking/{id} → 200 {"message":"Інтервал видалено."}.
400 — поля/дата/JSON; 404 — відсутній id; 409 — дубль/перетин/не DRAFT; 500 — відмова сховища.
POST/PUT JSON поля: id,resident,space,start,end; кожне рядок або null.
