# Qərarlar

## 1. Dənəvərlik
- Seçim: bir sətir bir ziyarət (event_id).
- Rədd edilən: gün × filial × məşq üzrə toplanmış sətirlər.
- Səbəb: toplanmış cədvəldə üzv səviyyəsi itir və SCD 2 versiyasına bağlamaq olmur.

## 2. Surroqat açar
- Seçim: dim_person üçün ayrıca person_key.
- Rədd edilən: person_id-ni birbaşa açar kimi istifadə etmək.
- Səbəb: SCD 2-də bir üzvün bir neçə sətri olur, person_id unikal qalmır.

## 3. SCD tipi
- Seçim: tip 2.
- Rədd edilən: tip 1 (üstünə yazmaq).
- Səbəb: tip 1 tarixçəni silir və keçmiş ziyarətlər yeni filiala keçir (Nərimanov üçün fərq 5222.18).

## 4. Dəyişməyən dəyərlər
- Seçim: filial və plan eyni qalırsa, yeni versiya yaratmamaq (9 hal).
- Rədd edilən: hər sətir üçün yeni versiya.
- Səbəb: eyni məlumatlı təkrar versiyalar mənasızdır.

## 5. Sıralama funksiyası
- Seçim: RANK.
- Rədd edilən: DENSE_RANK və ROW_NUMBER.
- Səbəb: ROW_NUMBER bərabər gəlirlilərdən birini təsadüfi atır, DENSE_RANK isə siyahını daha çox genişləndirə bilər.

## 6. Verilənlər bazası
- Seçim: DuckDB.
- Rədd edilən: PostgreSQL.
- Səbəb: server tələb etmir, lokal analitik iş üçün kifayətdir.