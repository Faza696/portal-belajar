# Praktikum 2_Latihan Soal Chapter 5_MSP.xlsx — lembar 6 (Soal 10)

Visibilitas visible. Rentang gabungan A4:C4, A2:C2, A21:C21. Cache rumus mengikuti nilai yang tersimpan di sumber.

## Butir 01

~~~text
Baris 1
A1 = SOAL 10: Peluang & Rata-rata Hipergeometrik
~~~

## Butir 02

~~~text
Baris 5
A5 = N (total populasi)
B5 = 10
~~~

## Butir 03

~~~text
Baris 6
A6 = A (jumlah 'ilegal' dalam populasi)
B6 = 4
~~~

## Butir 04

~~~text
Baris 7
A7 = n (ukuran sampel)
B7 = 3
~~~

## Butir 05

~~~text
Baris 8
A8 = X (jumlah ilegal dalam sampel)
B8 = 2
~~~

## Butir 06

~~~text
Baris 10
A10 = Jawaban a: Peluang
~~~

## Butir 07

~~~text
Baris 11
A11 = C(A,X) = C(4,2)
B11 = =FACT(B6)/(FACT(B8)*FACT(B6-B8))
C11 = C(a,b) = a! / [ b!(a−b)! ]
~~~

## Butir 08

~~~text
Baris 12
A12 = C(N−A, n−X) = C(6,1)
B12 = =FACT(B5-B6)/(FACT(B7-B8)*FACT(B5-B6-(B7-B8)))
~~~

## Butir 09

~~~text
Baris 13
A13 = C(N,n) = C(10,3)
B13 = =FACT(B5)/(FACT(B7)*FACT(B5-B7))
~~~

## Butir 10

~~~text
Baris 14
A14 = P(X=2) = C(4,2)·C(6,1) / C(10,3)
B14 = =B11*B12/B13
C14 = P(X) = [ C(A,X) · C(N−A, n−X) ] / C(N,n)
~~~

## Butir 11

~~~text
Baris 15
A15 = Fungsi Excel: HYPGEOMDIST
B15 = =HYPGEOM.DIST(B8;B7;B6;B5;0)
~~~

## Butir 12

~~~text
Baris 17
A17 = Jawaban b: Rata-rata
~~~

## Butir 13

~~~text
Baris 18
A18 = μ = n · A / N
B18 = =B7*B6/B5
~~~

## Butir 14

~~~text
Baris 20
A20 = 5. Kesimpulan
~~~

## Butir 15

~~~text
Baris 21
A21 = Peluang tepat 2 dari 3 komputer terpilih berperangkat lunak ilegal = 0,30 (30%). Rata-rata komputer ilegal dalam sampel = 1,2 unit.
~~~

## Butir 16

~~~text
Gambar 1, jangkar baris 2 kolom 1 — lembar-06-gambar-01.png
~~~

## Butir 17

~~~text
Gambar 2, jangkar baris 3 kolom 1 — lembar-06-gambar-02.png
~~~
