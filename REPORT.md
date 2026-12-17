# Həftə 3: Ulduz sxemi və analitik SQL (ID: 2026201210)

## 1. Domen
Domen fitnes klubudur, filiallar: Binəqədi, Nərimanov, Xətai. Üzvlər standart və ya premium planla qeydiyyatdadır. Üzv filiala gəlib bir məşqdə iştirak edir və bu ziyarət kimi qeyd olunur. Klub ziyarət sayını və gəliri filial, ay və məşq üzrə izləyir.

**Dənəvərlik:** fact_visit cədvəlində bir sətir bir ziyarət hadisəsidir (event_id).

## 2. Sxem
Əl ilə çəkilmiş sxem: `schema.jpg`. DDL: `schema.sql`. Baza: DuckDB.
Gəlir = quantity × məşqin qiyməti.

## 3. Yükləmə
| Cədvəl | Sətir |
|---|---|
| dim_date | 332 |
| dim_branch | 3 |
| dim_item | 300 |
| dim_person | 841 (800 üzv + 41 yeni versiya) |
| fact_visit | 25000 |

## 4. SCD tip 2
50 dəyişiklikdən 41-i tətbiq edildi, 9-u cari dəyərlə eyni olduğu üçün ötürüldü. Ən çox dəyişən üzvlər 61 və 274-dür (hər birində 3 versiya): `queries/scd2_versions.sql`.

| person_id | filial | plan | valid_from | valid_to |
|---|---|---|---|---|
| 61 | Xətai | premium | 2026-01-01 | 2026-07-01 |
| 61 | Binəqədi | premium | 2026-07-01 | 2026-11-01 |
| 61 | Nərimanov | premium | 2026-11-01 | 9999-12-31 |

## 5. Analitik sorğular

### a. Filial üzrə aylıq ziyarət və gəlir (33 sətir)
| filial | ay | ziyarət | gəlir |
|---|---|---|---|
| Binəqədi | 1 | 736 | 37202.54 |
| Binəqədi | 2 | 793 | 42557.79 |
| Binəqədi | 3 | 727 | 36252.74 |

### b. Hər ayın top-3 məşqi (33 sətir)
| ay | məşq | gəlir | yer |
|---|---|---|---|
| 1 | məşq_158 | 1340.15 | 1 |
| 1 | məşq_115 | 1257.64 | 2 |
| 1 | məşq_95 | 1216.80 | 3 |

RANK seçildi: bərabər gəlirli məşqlər eyni yeri alır və sonrakı yer atlanır, beləliklə "top-3" mənası qorunur. DENSE_RANK bərabərlik olanda daha çox fərqli gəlir səviyyəsi qaytara bilərdi.

### c. Aylıq artım faizi (LAG)
| filial | ay | gəlir | artım % |
|---|---|---|---|
| Binəqədi | 1 | 37202.54 | NULL |
| Binəqədi | 2 | 42557.79 | 14.39 |
| Binəqədi | 3 | 36252.74 | -14.82 |

### d. İstifadə olunmamış məşqlər
Nəticə 0 sətirdir: 300 məşqin hamısı ən azı bir dəfə istifadə olunub.

### e. SCD 1 və SCD 2 (üzvün filialı üzrə gəlir)
| filial | SCD 2 | SCD 1 | fərq |
|---|---|---|---|
| Binəqədi | 431812.80 | 431408.27 | -404.53 |
| Nərimanov | 432528.65 | 437750.83 | 5222.18 |
| Xətai | 428841.82 | 424024.17 | -4817.65 |

Ümumi gəlir hər iki halda 1293183.27-dir, yalnız filiallar arasında bölgü dəyişir. Keçmiş nəticəni qiymətləndirən rəhbər üçün SCD 2 uyğundur, çünki gəliri ziyarət anındakı filiala yazır. Hazırkı üzv bazasının dəyərini görmək istəyən rəhbər üçün SCD 1 uyğundur.

### f. İndeks və EXPLAIN ANALYZE
e sorğusu (ən çox join olan) yoxlanıldı: indeksdən əvvəl 0.0156 san, sonra 0.0097 san. Hər iki planda Sequential Scan qalıb, yəni DuckDB indeksdən istifadə etməyib. Vaxt fərqini indeksin təsiri saymaq olmaz. Planlar: `queries/f_explain_before.txt`, `queries/f_explain_after.txt`.

## 6. SQL injection
Lokal test bazasında `' OR '1'='1` girişi sətir birləşdirməli funksiyada 3 filialın hamısını qaytardı. Parametrli funksiyada nəticə boş oldu: `injection_demo.py`.

## 7. İstifadə olunan alətlər
- `range`: dim_date bütün tarixlərlə bir INSERT … SELECT sorğusu ilə dolduruldu.
- `QUALIFY`: pəncərə funksiyasının nəticəsi alt sorğusuz filtrləndi.