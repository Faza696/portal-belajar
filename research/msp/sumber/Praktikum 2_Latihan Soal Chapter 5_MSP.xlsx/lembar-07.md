# Praktikum 2_Latihan Soal Chapter 5_MSP.xlsx — lembar 7 (Soal 13)

Visibilitas visible. Rentang gabungan A10:C10, A25:C25, A11:C11, A12:C12, A4:C4, A2:C2. Cache rumus mengikuti nilai yang tersimpan di sumber.

## Butir 01

~~~text
Baris 1
A1 = SOAL 13: Penyesuaian Skala Interval Waktu (Poisson)
~~~

## Butir 02

~~~text
Baris 6
A6 = λ per jam
B6 = 4
~~~

## Butir 03

~~~text
Baris 7
A7 = Interval waktu baru (jam)
B7 = 0.5
C7 = 30 menit = 0,5 jam
~~~

## Butir 04

~~~text
Baris 8
A8 = X (jumlah panggilan)
B8 = 3
~~~

## Butir 05

~~~text
Baris 9
A9 = e (konstanta Euler)
B9 = 2.71828
~~~

## Butir 06

~~~text
Baris 11
A11 = λ baru = λ per jam × lama interval (jam)  → rata-rata Poisson harus disesuaikan dengan panjang interval.
~~~

## Butir 07

~~~text
Baris 12
A12 = P(X) = (e⁻λ · λˣ) / X!
~~~

## Butir 08

~~~text
Baris 14
A14 = Jawaban a: λ untuk 30 menit
~~~

## Butir 09

~~~text
Baris 15
A15 = λ baru = 4 × 0,5
B15 = =B6*B7
C15 = panggilan per 30 menit
~~~

## Butir 10

~~~text
Baris 17
A17 = Jawaban b: P(X=3)
~~~

## Butir 11

~~~text
Baris 18
A18 = e⁻λ = e⁻²
B18 = =B9^(-B15)
~~~

## Butir 12

~~~text
Baris 19
A19 = λˣ = 2³
B19 = =B15^B8
~~~

## Butir 13

~~~text
Baris 20
A20 = X! = 3!
B20 = =FACT(B8)
~~~

## Butir 14

~~~text
Baris 21
A21 = P(X=3) = (e⁻λ · λˣ) / X!
B21 = =B18*B19/B20
~~~

## Butir 15

~~~text
Baris 22
A22 = Fungsi Excel: POISSON
B22 = =POISSON(B8;B15;FALSE())
~~~

## Butir 16

~~~text
Baris 24
A24 = Kesimpulan
~~~

## Butir 17

~~~text
Baris 25
A25 = Rata-rata panggilan dalam 30 menit adalah 2. Peluang tepat 3 panggilan dalam 30 menit ≈ 0,1804 atau 18,04%.
~~~

## Butir 18

~~~text
Gambar 1, jangkar baris 2 kolom 1 — lembar-07-gambar-01.png
~~~
